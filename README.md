\# Banking Data Engineering Pipeline



An end-to-end data engineering project that extracts banking transaction data from PostgreSQL, processes it using Python, and builds analytics-ready datasets using the Bronze, Silver, and Gold architecture.



\## Project Overview



This project simulates a banking transaction data pipeline. It demonstrates how transactional data can be incrementally extracted, cleaned, validated, transformed, and monitored.



\## Architecture



\*\*PostgreSQL (Banking OLTP) → Python Extraction → Bronze → Silver → Gold → Data Quality Checks\*\*



\## Technology Stack



\- Python

\- PostgreSQL

\- SQL

\- Psycopg

\- Python CSV Module

\- Git and GitHub

\- python-dotenv



\## Pipeline Workflow



1\. \*\*Incremental Extraction:\*\* Extracts new transactions using a transaction ID watermark.

2\. \*\*Bronze Layer:\*\* Stores raw transaction data.

3\. \*\*Silver Layer:\*\* Validates transaction records and separates rejected records.

4\. \*\*Gold Layer:\*\* Creates daily transaction analytics.

5\. \*\*Data Quality:\*\* Checks record counts, duplicates, positive amounts, transaction status, required fields, and Gold reconciliation.

6\. \*\*Pipeline Logging:\*\* Records execution status, record counts, and error messages in PostgreSQL.



\## Reliability Features



\- Incremental data extraction

\- Duplicate record handling

\- Data validation and quarantine

\- Pipeline execution logging

\- Failure detection

\- Recovery testing



\## Run Locally



\### 1. Install dependencies



```bash

pip install psycopg\[binary] python-dotenv

```



\### 2. Configure environment variables



Create a `.env` file using `.env.example` as a template.



\### 3. Run the pipeline



```bash

python run\_pipeline.py

```



\## Data Quality Results



The pipeline has successfully passed six data quality checks during testing.



\## Project Status



Core pipeline implementation, data quality validation, execution logging, and failure recovery testing completed.



\## Future Improvements



\- Add automated pipeline scheduling with Apache Airflow.

\- Move data storage from local CSV files to Amazon S3.

\- Add automated monitoring and alerting.

\- Improve pipeline recovery and checkpoint reliability.



\## Security



Database credentials and local transaction data are excluded from Git tracking. Never commit actual credentials or sensitive banking data.



\## Author



Data Engineering Portfolio Project

