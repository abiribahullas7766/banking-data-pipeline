

# Banking Data Engineering Pipeline



An end-to-end data engineering project built with Python and PostgreSQL to process banking transactions through a Bronze, Silver, and Gold architecture.



## Project Overview



This project simulates a banking transaction data pipeline. It extracts transaction records incrementally, validates and transforms data, generates analytics, and monitors pipeline execution.



## Architecture



PostgreSQL OLTP → Python Extraction → Bronze → Silver → Gold → Data Quality Checks



## Technology Stack



\- Python

\- PostgreSQL

\- SQL

\- Psycopg

\- Python CSV Module

\- python-dotenv

\- Git and GitHub



## Pipeline Workflow



1\. **Incremental Extraction:** Extracts new transactions using a transaction ID watermark.

2\. **Bronze Layer:** Stores raw transaction records.

3\. **Silver Layer:** Validates records and separates rejected records.

4\. **Gold Layer:** Generates daily transaction analytics.

5\. **Data Quality:** Runs six validation and reconciliation checks.

6\. **Pipeline Logging:** Stores execution status, record counts, and error messages in PostgreSQL.



## Reliability Features



\- Incremental data extraction

\- Duplicate record handling

\- Data validation and quarantine

\- Pipeline execution logging

\- Failure detection

\- Failure recovery testing



## Data Quality Results



Six data quality checks passed during project testing.



## Run Locally



### Install dependencies



```bash

pip install psycopg\[binary] python-dotenv

```



### Configure environment



Create a `.env` file using `.env.example` as a reference. Add your local PostgreSQL credentials.



### Run the pipeline



```bash

python run\_pipeline.py

```



## Future Improvements



\- Amazon S3 integration

\- Apache Airflow orchestration

\- Automated monitoring and alerting

\- Improved checkpoint and recovery mechanisms



## Security



Database credentials and generated transaction CSV files are excluded from Git tracking. Never commit real credentials or sensitive banking data.



## Author



Data Engineering Portfolio Project



