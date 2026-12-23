import os
from datetime import date

import pandas as pd
import plotly.express as px
import streamlit as st
from dotenv import load_dotenv
from pyathena import connect

load_dotenv()

st.set_page_config(
    page_title="RETAILX | Sales Intelligence",
    page_icon="📊",
    layout="wide"
)

def get_setting(key, default=""):
    try:
        return st.secrets.get(key, os.getenv(key, default))
    except Exception:
        return os.getenv(key, default)

REGION = get_setting("AWS_DEFAULT_REGION", "ap-southeast-2")
DATABASE = get_setting("ATHENA_DATABASE", "retailx_db")
WORKGROUP = get_setting("ATHENA_WORKGROUP", "primary")
STAGING_DIR = get_setting("ATHENA_S3_STAGING_DIR")

st.title("RETAILX | Sales Intelligence")
st.caption("Interactive sales analytics powered by Amazon Athena")

if not STAGING_DIR:
    st.error(
        "Missing ATHENA_S3_STAGING_DIR. Set it in your .env file to your Athena "
        "query-results S3 location, for example s3://YOUR-BUCKET/athena-results/."
    )
    st.stop()

@st.cache_resource
def get_connection():
    return connect(
        s3_staging_dir=STAGING_DIR,
        region_name=REGION,
        schema_name=DATABASE,
        work_group=WORKGROUP,
    )

@st.cache_data(ttl=300, show_spinner="Querying Amazon Athena...")
def load_data(query: str) -> pd.DataFrame:
    conn = get_connection()
    return pd.read_sql_query(query, conn)

try:
    kpis = load_data("""
        SELECT COUNT(*) AS transactions,
               ROUND(SUM(net_amount), 2) AS revenue,
               ROUND(AVG(net_amount), 2) AS average_order_value,
               COUNT(DISTINCT customer_id) AS customers
        FROM retailx_sales_final
    """)

    monthly = load_data("""
        SELECT SUBSTR(transaction_ts, 1, 7) AS sales_month,
               COUNT(*) AS transactions,
               ROUND(SUM(net_amount), 2) AS revenue
        FROM retailx_sales_final
        GROUP BY 1
        ORDER BY 1
    """)

    categories = load_data("""
        SELECT p.category,
               COUNT(*) AS transactions,
               ROUND(SUM(s.net_amount), 2) AS revenue
        FROM retailx_sales_final s
        JOIN retailx_ref_products_csv p ON s.product_id = p.product_id
        GROUP BY p.category
        ORDER BY revenue DESC
    """)

    channels = load_data("""
        SELECT channel,
               COUNT(*) AS transactions,
               ROUND(SUM(net_amount), 2) AS revenue,
               ROUND(AVG(net_amount), 2) AS average_order_value
        FROM retailx_sales_final
        GROUP BY channel
        ORDER BY revenue DESC
    """)

    top_products = load_data("""
        SELECT p.product_name, p.category,
               SUM(s.quantity) AS units_sold,
               ROUND(SUM(s.net_amount), 2) AS revenue
        FROM retailx_sales_final s
        JOIN retailx_ref_products_csv p ON s.product_id = p.product_id
        GROUP BY p.product_name, p.category
        ORDER BY revenue DESC
        LIMIT 10
    """)

    a, b, c, d = st.columns(4)
    a.metric("Transactions", f"{int(kpis.iloc[0]['transactions']):,}")
    b.metric("Revenue", f"{kpis.iloc[0]['revenue']:,.0f}")
    c.metric("Average order value", f"{kpis.iloc[0]['average_order_value']:,.2f}")
    d.metric("Customers", f"{int(kpis.iloc[0]['customers']):,}")

    left, right = st.columns(2)
    with left:
        st.subheader("Monthly revenue")
        st.plotly_chart(
            px.bar(monthly, x="sales_month", y="revenue", title="Revenue by month"),
            use_container_width=True,
        )
    with right:
        st.subheader("Revenue by category")
        st.plotly_chart(
            px.pie(categories, names="category", values="revenue", hole=0.45),
            use_container_width=True,
        )

    left, right = st.columns(2)
    with left:
        st.subheader("Channel performance")
        st.plotly_chart(
            px.bar(channels, x="channel", y="revenue", color="channel",
                   title="Revenue by sales channel"),
            use_container_width=True,
        )
    with right:
        st.subheader("Top 10 products")
        st.dataframe(top_products, use_container_width=True, hide_index=True)

    st.subheader("Detailed category performance")
    st.dataframe(categories, use_container_width=True, hide_index=True)

    with st.expander("View channel metrics"):
        st.dataframe(channels, use_container_width=True, hide_index=True)

    st.caption(
        f"Source: Athena database `{DATABASE}`, table `retailx_sales_final`. "
        "Reference join: `retailx_ref_products_csv`."
    )

except Exception as exc:
    st.error("The Athena dashboard query failed.")
    st.code(str(exc))
    st.info(
        "Check AWS credentials, Athena permissions, workgroup, database/table names, "
        "and that the query-results S3 location is writable."
    )

if st.button("Refresh dashboard"):
    st.cache_data.clear()
    st.rerun()
