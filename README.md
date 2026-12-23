# RETAILX – Enterprise Data Engineering

## Project Overview

RETAILX is an enterprise-style retail data engineering project focused on building a reliable pipeline to ingest, profile, validate, transform, and analyze retail data.

The project uses sales, customer, product, store, supplier, inventory, and customer activity datasets.

## Technology Stack

- **Programming:** Python, Pandas
- **Database:** Oracle SQL, PL/SQL
- **Big Data:** PySpark
- **Cloud:** AWS S3, AWS Glue, AWS Athena, AWS Lambda
- **Monitoring:** Amazon CloudWatch
- **Version Control:** Git, GitHub

## Project Architecture

Raw Data → Data Profiling → Data Validation → Oracle Staging → Data Warehouse → Analytics

AWS integration and PySpark processing extend the pipeline.

## Project Modules

1. Data Profiling
2. Data Ingestion
3. Data Validation and Quarantine
4. Oracle Data Warehouse
5. Advanced SQL Analytics
6. PySpark Processing
7. AWS Cloud Integration
8. Pipeline Monitoring
9. Reliability and Testing

## Current Implementation Status

| Component | Status |
|---|---|
| Dataset inventory | Completed |
| Data profiling | Completed |
| Data quality checks | Completed |
| GitHub repository setup | Completed |
| Oracle pipeline | Pending |
| PySpark transformation | Pending |
| AWS integration | Pending |
| Automated testing | Pending |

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

## Running the Python Profiling Scripts

Activate the virtual environment:

```powershell
.\venv\Scripts\Activate.ps1
```

Install dependencies:

```powershell
pip install -r requirements.txt
```

Run profiling:

```powershell
python src/profiling/profile_inventory.py
python src/profiling/profile_quality.py
```

## Data Privacy

Raw datasets, processed files, credentials, and environment-specific secrets are excluded from version control where appropriate.

## Project Goal

Build a reliable and auditable retail data engineering pipeline with data quality controls, warehouse modeling, analytical SQL, distributed processing, and cloud integration.

## Author

**Prabhat Verma**

GitHub: [Prabhat2802](https://github.com/Prabhat2802)
