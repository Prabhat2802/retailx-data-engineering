
# RETAILX – Enterprise Data Engineering

## Project Overview

RETAILX is an enterprise-style retail data engineering project focused on ingesting, profiling, validating, transforming, and analyzing retail datasets.

The project uses sales, customer, product, store, supplier, inventory, and customer activity data.

## Technology Stack

- **Programming:** Python, Pandas
- **Database:** Oracle SQL, PL/SQL
- **Big Data:** PySpark
- **Cloud:** AWS S3, AWS Glue, AWS Athena, AWS Lambda
- **Monitoring:** Amazon CloudWatch
- **Version Control:** Git, GitHub

## Project Architecture

Raw Data → Data Profiling → Data Quality Validation → Oracle Staging → Data Warehouse → Analytics

PySpark supports nested customer activity data transformation. AWS integration is planned.

## Project Modules

1. Dataset Inventory and Profiling
2. Data Quality Checks
3. Oracle Raw and Staging Foundation
4. Data Validation and Quarantine
5. Data Warehouse and SQL Analytics
6. PySpark Customer Activity Transformation
7. AWS Cloud Integration
8. Monitoring and Reliability
9. Automated Testing

## Current Implementation Status

| Component | Status |
|---|---|
| Dataset inventory | Completed |
| Data profiling reports | Completed |
| Data quality checks | Completed |
| GitHub repository setup | Completed |
| Oracle raw/staging/audit table foundation | Completed |
| Oracle validation procedure | Created; testing pending |
| End-to-end Oracle pipeline | Pending |
| PySpark nested JSON transformation | Completed |
| AWS cloud integration | Pending |
| Advanced SQL analytics | Pending |
| Automated testing | Pending |

## PySpark Transformation

The customer activity JSONL dataset contains nested device and context fields.

The PySpark script:
- Reads the JSONL source data.
- Flattens nested device and context fields.
- Converts event timestamps into timestamp and date columns.
- Writes transformed records to JSONL output.

Run:

```powershell
python src/pyspark/transform_customer_activity.py
```

The current local execution successfully processed 20,000 input records and produced 20,000 output records.

## Python Profiling

Activate the virtual environment:

```powershell
.\venv\Scripts\Activate.ps1
```

Install dependencies:

```powershell
pip install -r requirements.txt
```

Run profiling scripts:

```powershell
python src/profiling/profile_inventory.py
python src/profiling/profile_quality.py
```

## Oracle Foundation

Oracle objects created in the RETAILX workspace include:

- `RETAILX_RAW_SALES`
- `RETAILX_REJECTS`
- `RETAILX_STG_SALES`
- `RETAILX_BATCH_AUDIT`

A validation procedure has been created. End-to-end loading, reconciliation, and warehouse implementation remain in progress.

Setup SQL is available under `sql/staging/`.

## Repository Structure

```text
retailx-data-engineering/
├── aws/
├── data/
│   ├── raw/
│   ├── processed/
│   └── quarantine/
├── docs/
├── evidence/
├── logs/
├── reports/
├── sql/
│   ├── raw/
│   ├── staging/
│   ├── warehouse/
│   └── analytics/
├── src/
│   ├── profiling/
│   ├── ingestion/
│   ├── validation/
│   └── pyspark/
├── tests/
├── README.md
├── requirements.txt
└── .gitignore
```

## Data Privacy

Raw datasets, generated data files, credentials, and environment-specific secrets are excluded from version control where appropriate.

## Project Goal

Build a reliable and auditable retail data engineering pipeline with data quality controls, Oracle warehouse modeling, analytical SQL, distributed processing, and cloud integration.

## Author

**Prabhat Verma**

GitHub: [Prabhat2802](https://github.com/Prabhat2802)

## AWS Cloud Data Engineering Implementation

### AWS Services
- Amazon S3 – Raw and curated data storage.
- AWS Glue – Data catalog and crawlers.
- Amazon Athena – Serverless SQL analytics.
- Parquet + Snappy – Curated storage format.

### Data Pipeline
1. Uploaded source CSV and JSONL files to Amazon S3.
2. Created Glue database `retailx_db` and crawlers.
3. Catalogued raw sales and reference datasets.
4. Cleaned sales data using Athena SQL.
5. Stored curated data in Parquet format.
6. Created analytics queries for business insights.

### Data Quality Results
- Raw sales records: 300,500
- Final curated sales records: 299,254
- Duplicate transaction IDs removed.
- Invalid quantities, prices, discounts and timestamps filtered.
- Product reference data: 1,200 rows.

### Business Analytics
- Top revenue category: Electronics
- Highest transaction volume channel: Store
- Highest average order value: Mobile
- October 2026 revenue: 2.143 billion

### Analytics SQL
See `sql/athena/retailx_analytics.sql`.