
from pyspark.sql import SparkSession
from pyspark.sql.functions import col, to_timestamp, to_date

# Start Spark
spark = (
    SparkSession.builder
    .appName("RETAILX_CustomerActivity")
    .master("local[*]")
    .getOrCreate()
)

# Input and output paths
input_path = "data/raw/customer_activity.jsonl"
output_path = "data/processed/customer_activity"

# Read nested JSONL data
df = spark.read.json(input_path)

print("Original schema:")
df.printSchema()

# Flatten nested device and context fields
flat_df = df.select(
    col("event_id"),
    col("event_ts"),
    col("customer_id"),
    col("event_type"),
    col("device.type").alias("device_type"),
    col("device.os").alias("device_os"),
    col("context.campaign").alias("campaign"),
    col("context.source").alias("source")
)


# Parse event timestamp and derive event date
result_df = (
    flat_df
    .withColumn(
        "event_timestamp",
        to_timestamp(col("event_ts"))
    )
    .withColumn(
        "event_date",
        to_date(col("event_ts"))
    )
)

# Write transformed data in Parquet format
import os

os.makedirs("data/processed", exist_ok=True)

with open(
    "data/processed/customer_activity_transformed.jsonl",
    "w",
    encoding="utf-8"
) as file:
    for row in result_df.toJSON().toLocalIterator():
        file.write(row + "\n")

print("Input rows:", df.count())
print("Output rows:", result_df.count())

print("Transformed data:")
result_df.show(5, truncate=False)

spark.stop()
