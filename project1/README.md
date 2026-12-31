# E-commerce Analytics Mart
- **Requirement:** report paid sales by city.
- **Architecture:** source tables -> dim_customer and fact_sales -> report.
- **Implementation:** SQL in PostgreSQL; one fact row per paid order.
- **Optimisation:** at large scale, partition by date and load only new rows.
- **Failure handling:** rerunning rebuilds the mart; totals are compared with the source.
- **Interview point:** orders without a customer go to "Unknown", so revenue is not lost.
