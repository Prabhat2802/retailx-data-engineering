
from pathlib import Path
import pandas as pd
import json

def safe_value(value):
    if isinstance(value, (dict, list)):
        return json.dumps(value, sort_keys=True, default=str)
    return str(value)


def safe_duplicate_count(df):
    fingerprints = df.apply(
        lambda row: json.dumps(
            row.to_dict(),
            sort_keys=True,
            default=str
        ),
        axis=1
    )
    return int(fingerprints.duplicated().sum())

# Project folders
BASE_DIR = Path(__file__).resolve().parents[2]
RAW_DIR = BASE_DIR / "data" / "raw"
REPORT_DIR = BASE_DIR / "reports"

REPORT_DIR.mkdir(parents=True, exist_ok=True)

file_reports = []
column_reports = []

print("\nRETAILX DATA PROFILING")
print("=" * 60)

for file_path in sorted(RAW_DIR.iterdir()):

    if not file_path.is_file():
        continue

    print(f"\nInspecting: {file_path.name}")

    try:
        # Read CSV or JSONL
        if file_path.suffix.lower() == ".csv":
            df = pd.read_csv(file_path, low_memory=False)

        elif file_path.suffix.lower() == ".jsonl":
            df = pd.read_json(file_path, lines=True)

        else:
            print("Skipped: unsupported format")
            continue

        row_count = len(df)
        column_count = len(df.columns)
        duplicate_count = safe_duplicate_count(df)

        file_reports.append({
            "file_name": file_path.name,
            "file_type": file_path.suffix,
            "row_count": row_count,
            "column_count": column_count,
            "duplicate_rows": duplicate_count
        })

        print(f"Rows: {row_count}")
        print(f"Columns: {column_count}")
        print(f"Duplicate rows: {duplicate_count}")

        for column in df.columns:

            null_count = int(df[column].isna().sum())

            column_reports.append({
                "file_name": file_path.name,
                "column_name": str(column),
                "data_type": str(df[column].dtype),
                "null_count": null_count,
                "null_percentage": round(
                    (null_count / row_count * 100)
                    if row_count else 0, 2
                ),
                "distinct_values": int(
    df[column].map(safe_value).nunique()
)
            })

    except Exception as error:
        print(f"ERROR: {error}")

# Save file-level inventory
file_df = pd.DataFrame(file_reports)
file_df.to_csv(
    REPORT_DIR / "file_inventory.csv",
    index=False
)

# Save column-level profile
column_df = pd.DataFrame(column_reports)
column_df.to_csv(
    REPORT_DIR / "column_profile.csv",
    index=False
)

# Save combined JSON report
report = {
    "total_files_profiled": len(file_reports),
    "total_rows": sum(
        item["row_count"] for item in file_reports
    ),
    "files": file_reports,
    "columns": column_reports
}

with open(
    REPORT_DIR / "profiling_report.json",
    "w",
    encoding="utf-8"
) as output_file:
    json.dump(report, output_file, indent=4)

print("\n" + "=" * 60)
print("PROFILING COMPLETED")
print(f"Files profiled: {len(file_reports)}")
print(f"Total rows: {report['total_rows']}")
print(f"Reports saved in: {REPORT_DIR}")
