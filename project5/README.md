# API Ingestion Framework
- **Requirement:** collect user data from an API.
- **Architecture:** API -> select fields -> JSON file.
- **Implementation:** Python with requests and logging.
- **Optimisation:** for large APIs, fetch page by page.
- **Failure handling:** timeout, retries with backoff, safe file replacement.
- **Interview point:** a failed run does not leave a half-written output.
