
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
