# Sales Batch ETL
- **Requirement:** turn raw sales into clean data and city totals.
- **Architecture:** CSV -> type checks and deduplication -> partitioned Parquet.
- **Implementation:** PySpark.
- **Optimisation:** partition by order date.
- **Failure handling:** bad rows are separated and counted; reruns overwrite output.
- **Interview point:** for daily loads, use dynamic partition overwrite.
