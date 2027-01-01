# Configurable File Ingestion Pipeline
- **Requirement:** load every CSV file from a folder.
- **Architecture:** input folder -> column and value checks -> output and rejected files.
- **Implementation:** Python with a JSON config file.
- **Optimisation:** for large data, use PySpark and skip already processed files.
- **Failure handling:** bad files and rows are recorded with reasons.
- **Interview point:** keying by id prevents duplicates.
