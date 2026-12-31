# Incremental ETL Pipeline
- **Requirement:** load only new or changed orders.
- **Architecture:** source -> watermark filter -> deduplicate -> target.
- **Implementation:** PostgreSQL function with an upsert.
- **Optimisation:** index loaded_at so new rows are found quickly.
- **Failure handling:** load and watermark update succeed or fail together; reruns are safe.
- **Interview point:** filtering on arrival time catches late data. Concurrent loads with equal or late timestamps need an overlap window.
