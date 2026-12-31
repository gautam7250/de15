# CDC Ingestion Framework
- **Requirement:** apply source inserts, updates and deletes.
- **Architecture:** change events -> latest event per order -> target.
- **Implementation:** PostgreSQL upsert using a sequence number.
- **Optimisation:** at large scale, process only new events.
- **Failure handling:** duplicates and reruns do not change the result.
- **Interview point:** soft deletes and sequence checks protect against old events.
