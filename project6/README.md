# Data Quality Validation Framework
- **Requirement:** stop bad data from reaching users.
- **Architecture:** JSON input -> checks -> good and bad files.
- **Implementation:** Python checks for missing and duplicate values.
- **Optimisation:** for large data, use pandas or PySpark.
- **Failure handling:** bad rows are saved with their reasons.
- **Interview point:** quarantine keeps bad data visible and recoverable.
