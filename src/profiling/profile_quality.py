import pandas as pd
from pathlib import Path
import re

RAW = Path("data/raw")
REPORTS = Path("reports")
REPORTS.mkdir(exist_ok=True)

issues = []

def add_issue(name, count, examples, impact):
    issues.append({
        "issue": name,
        "affected_rows": int(count),
        "examples": str(examples),
        "business_impact": impact
    })

# Load master data
customers = pd.read_csv(RAW / "customers.csv")
products = pd.read_csv(RAW / "products.csv")
stores = pd.read_csv(RAW / "stores.csv")
suppliers = pd.read_csv(RAW / "suppliers.csv")

# Master-data duplicate keys
for name, df, key in [
    ("customers", customers, "customer_id"),
    ("products", products, "product_id"),
    ("stores", stores, "store_id"),
    ("suppliers", suppliers, "supplier_id")
]:
    duplicates = df[df[key].duplicated(keep=False)]
    add_issue(
        f"Duplicate {name} business keys",
        len(duplicates),
        duplicates[key].head(5).tolist(),
        "Can cause ambiguous joins and incorrect reporting."
    )

# Master-data supplier references
bad_supplier = products[
    ~products["supplier_id"].isin(suppliers["supplier_id"])
]
add_issue(
    "Products referencing unknown suppliers",
    len(bad_supplier),
    bad_supplier["supplier_id"].head(5).tolist(),
    "Breaks product-to-supplier relationships."
)

# Sales files
sales_files = sorted(RAW.glob("sales_*.csv"))
sales_frames = []

for file in sales_files:
    df = pd.read_csv(file)
    df["_source_file"] = file.name
    sales_frames.append(df)

    # Filename format
    if not re.fullmatch(r"sales_\d{4}-\d{2}-\d{2}\.csv", file.name):
        add_issue(
            "Malformed sales filename",
            1,
            [file.name],
            "May cause incorrect date-based ingestion or partitioning."
        )

sales = pd.concat(sales_frames, ignore_index=True)

# Required fields (customer_id is intentionally excluded)
required = [
    "transaction_id", "transaction_ts", "store_id",
    "product_id", "quantity", "unit_price",
    "discount_pct", "payment_method", "channel",
    "gross_amount", "net_amount"
]

for column in required:
    bad = sales[column].isna() | (
        sales[column].astype(str).str.strip() == ""
    )
    add_issue(
        f"Missing required value: {column}",
        bad.sum(),
        sales.loc[bad, "_source_file"].head(5).tolist(),
        "Missing values can cause rejected or incomplete transactions."
    )

# Duplicate transaction IDs across all sales files
duplicate_ids = sales[
    sales["transaction_id"].duplicated(keep=False)
]
add_issue(
    "Duplicate transaction IDs",
    len(duplicate_ids),
    duplicate_ids["transaction_id"].head(5).tolist(),
    "Can double-count sales if duplicate business events are loaded."
)

# Numeric validation
for column in ["quantity", "unit_price", "discount_pct",
               "gross_amount", "net_amount"]:
    sales[column] = pd.to_numeric(sales[column], errors="coerce")

bad_quantity = sales["quantity"].isna() | (
    sales["quantity"] <= 0
) | (sales["quantity"] % 1 != 0)

add_issue(
    "Invalid quantity",
    bad_quantity.sum(),
    sales.loc[bad_quantity, "transaction_id"].head(5).tolist(),
    "Invalid quantities distort sales volume and inventory."
)

bad_price = sales["unit_price"].isna() | (sales["unit_price"] < 0)
add_issue(
    "Invalid unit price",
    bad_price.sum(),
    sales.loc[bad_price, "transaction_id"].head(5).tolist(),
    "Invalid prices distort revenue."
)

bad_discount = sales["discount_pct"].isna() | (
    (sales["discount_pct"] < 0) |
    (sales["discount_pct"] > 1)
)
add_issue(
    "Discount outside 0-to-1 range",
    bad_discount.sum(),
    sales.loc[bad_discount, "transaction_id"].head(5).tolist(),
    "Incorrect discounts produce inaccurate net revenue."
)

# Amount reconciliation
expected_gross = sales["quantity"] * sales["unit_price"]
bad_gross = (
    sales["gross_amount"].isna() |
    ((sales["gross_amount"] - expected_gross).abs() > 0.02)
)
add_issue(
    "Gross amount calculation mismatch",
    bad_gross.sum(),
    sales.loc[bad_gross, "transaction_id"].head(5).tolist(),
    "Gross revenue may not reconcile with quantity and price."
)

expected_net = expected_gross * (1 - sales["discount_pct"])
bad_net = (
    sales["net_amount"].isna() |
    ((sales["net_amount"] - expected_net).abs() > 0.02)
)
add_issue(
    "Net amount calculation mismatch",
    bad_net.sum(),
    sales.loc[bad_net, "transaction_id"].head(5).tolist(),
    "Net revenue may be overstated or understated."
)

# Domain validation
bad_payment = ~sales["payment_method"].isin(
    ["UPI", "Card", "Cash", "NetBanking"]
)
add_issue(
    "Invalid payment method",
    bad_payment.sum(),
    sales.loc[bad_payment, "payment_method"].dropna().unique()[:5].tolist(),
    "Payment categories become inconsistent."
)

bad_channel = ~sales["channel"].isin(["Store", "Web", "Mobile"])
add_issue(
    "Invalid sales channel",
    bad_channel.sum(),
    sales.loc[bad_channel, "channel"].dropna().unique()[:5].tolist(),
    "Channel-level analytics become unreliable."
)

# Timestamp validation
parsed_dates = pd.to_datetime(sales["transaction_ts"], errors="coerce")
bad_dates = parsed_dates.isna()
add_issue(
    "Invalid transaction timestamp",
    bad_dates.sum(),
    sales.loc[bad_dates, "transaction_ts"].head(5).tolist(),
    "Invalid dates affect daily and monthly reporting."
)

# Referential integrity
bad_stores = ~sales["store_id"].isin(stores["store_id"])
add_issue(
    "Sales referencing unknown stores",
    bad_stores.sum(),
    sales.loc[bad_stores, "store_id"].dropna().unique()[:5].tolist(),
    "Sales cannot be reliably assigned to a store."
)

bad_products = ~sales["product_id"].isin(products["product_id"])
add_issue(
    "Sales referencing unknown products",
    bad_products.sum(),
    sales.loc[bad_products, "product_id"].dropna().unique()[:5].tolist(),
    "Sales cannot be reliably assigned to a product."
)

bad_customers = (
    sales["customer_id"].notna() &
    ~sales["customer_id"].isin(customers["customer_id"])
)
add_issue(
    "Sales referencing unknown non-null customers",
    bad_customers.sum(),
    sales.loc[bad_customers, "customer_id"].dropna().unique()[:5].tolist(),
    "Customer analytics may be incomplete."
)

# Save report
report = pd.DataFrame(issues)
report.to_csv(REPORTS / "quality_issues.csv", index=False)

print("\nQUALITY CHECK COMPLETE")
print("Total sales rows checked:", len(sales))
print("\nISSUE SUMMARY:")
print(report[["issue", "affected_rows"]].to_string(index=False))
print("\nReport saved to: reports/quality_issues.csv")
