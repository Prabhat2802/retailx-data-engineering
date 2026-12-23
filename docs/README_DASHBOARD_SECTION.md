## Streamlit Sales Dashboard (Amazon Athena)

A Streamlit dashboard queries the curated Athena table `retailx_sales_final` and joins the product reference table `retailx_ref_products_csv`.

### Dashboard features
- Sales KPIs: transactions, revenue, average order value and distinct customers
- Monthly revenue trend
- Product-category revenue
- Channel performance
- Top 10 products

### Run locally
1. Configure `.env` using `.env.example` and the Athena query-results S3 location from the `primary` workgroup.
2. Activate the virtual environment and install dependencies with `pip install -r requirements.txt`.
3. Run `streamlit run app.py`.

AWS credentials are obtained through the standard boto3 credential chain. Never commit `.env` or AWS credentials.
