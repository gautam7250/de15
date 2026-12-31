# Retention and Cohort Engine
- **Requirement:** measure how many customers return each month.
- **Architecture:** orders -> first month -> monthly activity -> retention report.
- **Implementation:** PostgreSQL CTEs and the FIRST_VALUE window function.
- **Optimisation:** for large data, pre-build a monthly activity table.
- **Failure handling:** rerunning rebuilds only the retention schema.
- **Interview point:** DISTINCT counts a customer once per month.
