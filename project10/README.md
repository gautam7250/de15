# Clickstream Sessionisation
- **Requirement:** group each user's clicks into sessions.
- **Architecture:** click events -> time gaps -> session numbers.
- **Implementation:** PySpark window functions with a 30-minute rule.
- **Optimisation:** watch for skew when a few users have most clicks.
- **Failure handling:** the same input gives the same result; bad timestamps need a check.
- **Interview point:** lag finds gaps, and a running sum numbers sessions.
