# RETAILX — Enterprise Retail Data Engineering & Sales Intelligence

<p align="center">

**An end-to-end retail data engineering project using Python, PySpark, Amazon S3, AWS Glue, Amazon Athena and Streamlit.**

[Live Dashboard](https://retailx-sales-intelligence.streamlit.app/) · [GitHub Repository](https://github.com/Prabhat2802/retailx-data-engineering)

</p>

---

## Overview

RETAILX is an enterprise-style retail data engineering project designed to ingest, validate, transform, curate and analyze retail datasets from multiple business domains.

The project demonstrates a cloud-based data lake and analytics workflow using AWS services, distributed data processing with PySpark, SQL-based data quality controls, and an interactive Streamlit dashboard powered by Amazon Athena.

### Live Application

**[Open RETAILX Sales Intelligence Dashboard](https://retailx-sales-intelligence.streamlit.app/)**

The dashboard connects to Amazon Athena and presents sales KPIs, revenue trends, category performance and channel analytics.

---

## Architecture

```mermaid
flowchart TD
    A[Retail Source Data<br/>CSV and JSONL] --> B[Amazon S3<br/>Raw Data Lake]
    B --> C[AWS Glue Crawlers]
    C --> D[Glue Data Catalog]
    D --> E[Amazon Athena]
    E --> F[Data Cleaning and Validation]
    F --> G[Curated Parquet Data<br/>Snappy Compression]
    G --> H[Athena Analytics Queries]
    H --> I[Streamlit Dashboard]
    J[Python and PySpark] --> K[Customer Activity Transformation]
    K --> L[Processed JSONL Output]
```

### Data Pipeline

1. **Ingestion:** Source datasets are uploaded to Amazon S3.
2. **Cataloging:** AWS Glue crawlers discover schemas and register tables.
3. **Profiling:** Python and Pandas are used for dataset profiling and quality analysis.
4. **Transformation:** Athena SQL removes duplicate transactions and invalid records.
5. **Curation:** Cleaned data is stored in Parquet format with Snappy compression.
6. **Analytics:** Athena executes business intelligence queries.
7. **Visualization:** Streamlit displays interactive sales analytics.

---

## Technology Stack

| Category | Technologies |
|---|---|
| Programming | Python |
| Data Processing | Pandas, PySpark |
| Cloud Storage | Amazon S3 |
| Data Catalog | AWS Glue |
| Query Engine | Amazon Athena |
| Data Format | CSV, JSONL, Parquet |
| Analytics | SQL |
| Dashboard | Streamlit, Plotly |
| Database Foundation | Oracle SQL, PL/SQL |
| Version Control | Git, GitHub |

---

## Dataset & Data Quality

The project uses retail datasets covering sales, customers, products, stores, suppliers, inventory movements and customer activity.

### Sales Data Quality Results

| Metric | Result |
|---|---:|
| Raw sales records | 300,500 |
| Final curated records | 299,254 |
| Duplicate transaction excess rows removed | 500 |
| Invalid timestamps in final dataset | 0 |
| Product reference records | 1,200 |

The final sales dataset is deduplicated and filtered for valid quantities, prices, discounts and timestamps.

---

## Business Intelligence

The curated sales dataset supports the following business analysis:

- Revenue by product category.
- Sales performance by channel.
- Monthly revenue analysis.
- Average order value.
- Customer and transaction KPIs.
- Product performance analysis.

### Key Findings

| Business Metric | Finding |
|---|---|
| Highest revenue category | Electronics |
| Highest transaction volume channel | Store |
| Highest average order value | Mobile |
| Reporting period | October 2026 |
| Total curated transactions | 299,254 |
| Total curated revenue | 2.143 billion |

---

## Streamlit Dashboard

**[Launch Live Dashboard](https://retailx-sales-intelligence.streamlit.app/)**

The dashboard uses PyAthena to query Amazon Athena and Plotly/Streamlit to present the results.

Features include:
- Sales performance KPIs.
- Revenue and category analysis.
- Channel performance.
- Interactive visualizations.
- Live querying of curated Athena tables.

---

## PySpark Transformation

The customer activity dataset contains nested JSONL records.

The PySpark transformation:
- Reads nested customer activity events.
- Flattens device and context fields.
- Extracts event timestamp information.
- Writes transformed records as JSONL.

**Previously validated execution:** 20,000 input records processed into 20,000 output records.

Run locally:

```bash
python src/pyspark/transform_customer_activity.py
```

---

## Repository Structure

```text
retailx-data-engineering/
│
├── aws/
├── data/
├── docs/
├── reports/
├── sql/
│   ├── athena/
│   ├── raw/
│   ├── staging/
│   ├── warehouse/
│   └── analytics/
│
├── src/
│   ├── profiling/
│   ├── ingestion/
│   ├── validation/
│   └── pyspark/
│
├── tests/
├── app.py
├── requirements.txt
├── .env.example
├── .gitignore
└── README.md
```

---

## Run Locally

### 1. Clone the repository

```bash
git clone https://github.com/Prabhat2802/retailx-data-engineering.git
cd retailx-data-engineering
```

### 2. Create and activate a virtual environment

```bash
python -m venv venv
```

Windows:

```powershell
.\venv\Scripts\Activate.ps1
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Configure Athena

Copy `.env.example` to `.env` and configure:

```env
AWS_DEFAULT_REGION=ap-southeast-2
ATHENA_DATABASE=retailx_db
ATHENA_WORKGROUP=primary
ATHENA_S3_STAGING_DIR=s3://YOUR-BUCKET/athena-results/
```

Configure AWS credentials using a local AWS CLI profile or another supported AWS credential provider.

### 5. Launch the dashboard

```bash
streamlit run app.py
```

The AWS identity used by the application needs appropriate Athena, Glue Catalog and S3 permissions.

For Streamlit Community Cloud, configure the equivalent settings and AWS credentials using the app's Secrets settings. Never commit `.env` or AWS credentials to GitHub.

---

## Oracle Data Warehouse Foundation

The Oracle APEX implementation includes foundational objects for:

- Raw sales data.
- Staging sales data.
- Rejected records.
- Batch audit tracking.
- Date, product, customer and store dimensions.
- Sales fact table.
- Product source and SCD Type 2 loading procedure.

**Implementation note:** Oracle validation and product-loading procedures have been created, but end-to-end ingestion, reconciliation, dimension/fact population and full testing remain unfinished. These components should not be considered production-ready.

---

## Implementation Status

| Component | Status |
|---|---|
| Dataset inventory and profiling | Completed |
| Python data quality analysis | Completed |
| PySpark customer activity transformation | Completed |
| Amazon S3 raw data lake | Completed |
| AWS Glue crawlers and catalog | Completed |
| Athena cleaning and Parquet curation | Completed |
| Athena business analytics | Completed |
| Streamlit dashboard | Deployed |
| GitHub repository | Completed |
| Oracle staging and warehouse foundation | Partially completed |
| End-to-end Oracle ETL | Pending |
| Automated end-to-end testing | Pending |
| AWS monitoring and orchestration | Future enhancement |

---

## Future Enhancements

- Automate ingestion and transformation workflows.
- Add scheduled orchestration and monitoring.
- Expand automated data quality testing.
- Complete Oracle dimensional warehouse loading.
- Add incremental processing and change data capture.
- Improve dashboard filtering and drill-down capabilities.

---

## Data Privacy

Raw datasets, local virtual environments, environment files and credentials are excluded from version control where appropriate.

AWS credentials must be stored securely and never committed to the repository.

---

## Author

**Prabhat Verma**

GitHub: [@Prabhat2802](https://github.com/Prabhat2802)

Project: [RETAILX Data Engineering](https://github.com/Prabhat2802/retailx-data-engineering)
