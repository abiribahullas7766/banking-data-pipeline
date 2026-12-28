# Banking Data Engineering Pipeline

An end-to-end data engineering project built with Python and PostgreSQL to process banking transactions through a Bronze, Silver, and Gold architecture.

## Project Overview

This project simulates a banking transaction data pipeline. It extracts transaction records incrementally from a PostgreSQL OLTP database, validates and transforms data, generates analytics-ready datasets, and monitors pipeline execution.

The goal is to demonstrate practical data engineering concepts through a real-world-inspired banking use case.

## Architecture

```mermaid
flowchart TD
    A["PostgreSQL Banking OLTP"] --> B["Python Incremental Extraction"]
    B --> C["Bronze Layer<br/>Raw Transactions"]
    C --> D["Silver Layer<br/>Clean & Validate"]
    D --> E["Gold Layer<br/>Daily Analytics"]
    D --> F["Quarantine<br/>Rejected Records"]
    E --> G["Data Quality Checks"]
    G --> H["Pipeline Run Log<br/>PostgreSQL"]
```

## Technology Stack

- Python
- PostgreSQL
- SQL
- Psycopg
- Python-dotenv
- CSV-based data processing
- Git and GitHub

## Key Features

### 1. Incremental Data Extraction
- Extracts only new transactions using a transaction ID watermark.
- Tracks the last successfully processed transaction ID.
- Skips duplicate records already present in Bronze.

### 2. Bronze Layer
- Stores raw transaction records extracted from PostgreSQL.
- Preserves source data for downstream processing.

### 3. Silver Layer
- Validates transaction amounts.
- Checks transaction status.
- Detects invalid sender and receiver combinations.
- Validates required fields.
- Separates rejected records into a quarantine dataset.

### 4. Gold Layer
- Generates daily transaction analytics.
- Produces analytics-ready summary data.

### 5. Data Quality Checks
The pipeline performs six checks:

- Record count validation.
- Duplicate transaction ID detection.
- Positive transaction amount validation.
- Transaction status validation.
- Required field validation.
- Gold and Silver amount reconciliation.

### 6. Pipeline Monitoring
- Executes pipeline steps in sequence.
- Detects failed pipeline steps.
- Records execution status in PostgreSQL.
- Tracks Bronze, Silver, and rejected record counts.
- Stores pipeline error messages.

## Project Structure

```text
banking_data_pipeline/
│
├── bronze/
│   └── raw_transactions.csv
│
├── silver/
│   ├── clean_transactions.csv
│   └── quarantine_transactions.csv
│
├── gold/
│   └── daily_transaction_summary.csv
│
├── db_config.py
├── test_connection.py
├── extract_transactions.py
├── incremental_extract.py
├── silver_transform.py
├── gold_analytics.py
├── data_quality_check.py
├── run_pipeline.py
│
├── last_transaction_id.txt
├── .env.example
├── .gitignore
└── README.md
```

## Setup and Installation

### 1. Clone the Repository

```bash
git clone https://github.com/abiribahullas7766/banking-data-pipeline.git
cd banking-data-pipeline
```

### 2. Install Dependencies

```bash
pip install "psycopg[binary]" python-dotenv
```

### 3. Configure Environment Variables

Create a `.env` file in the project root:

```env
BANKING_DB_HOST=localhost
BANKING_DB_PORT=5432
BANKING_DB_NAME=banking_oltp
BANKING_DB_USER=postgres
BANKING_DB_PASSWORD=your_postgres_password
```

Never commit your actual `.env` file or database credentials to GitHub.

### 4. Database Configuration

Configure the PostgreSQL database and required project tables before running the pipeline.

The Python scripts connect to the database using the configuration in `db_config.py`.

## Running the Pipeline

Run the complete pipeline:

```bash
python run_pipeline.py
```

The pipeline executes the following steps:

1. Incremental transaction extraction.
2. Silver layer transformation and validation.
3. Gold analytics generation.
4. Data quality checks.
5. Pipeline execution logging.

## Expected Output

A successful execution should display:

```text
DATA QUALITY REPORT

Record count: PASS
Duplicate check: PASS
Positive amount: PASS
Transaction status: PASS
Required fields: PASS
Gold reconciliation: PASS

Overall: PASS

PIPELINE COMPLETED SUCCESSFULLY!
```

## Learning Outcomes

This project demonstrates practical experience with:

- PostgreSQL database connectivity.
- Python-based ETL development.
- Incremental data extraction.
- Watermark-based processing.
- Bronze, Silver, and Gold architecture.
- Data validation and quarantine handling.
- Analytics dataset generation.
- Pipeline orchestration using Python.
- Execution monitoring and error logging.
- Git version control.

## Future Improvements

- Implement automated pipeline scheduling with Apache Airflow.
- Move raw and processed data to Amazon S3.
- Add automated testing and CI/CD.
- Improve failure recovery and checkpoint management.
- Introduce cloud-based data processing.

## Author

**Md Abiribah Ullas**

GitHub: [abiribahullas7766](https://github.com/abiribahullas7766)
