
import csv
import sys
import subprocess
from datetime import datetime, timezone

from db_config import get_db_connection

PIPELINE_NAME = "Banking Data Pipeline"

STEPS = [
    "incremental_extract.py",
    "silver_transform.py",
    "gold_analytics.py",
    "data_quality_check.py"
]


def count_records(path):
    try:
        with open(path, "r", encoding="utf-8") as file:
            return sum(1 for _ in csv.DictReader(file))
    except FileNotFoundError:
        return 0


run_id = None
status = "FAILED"
error_message = None

# Initialize counts
bronze_count = 0
silver_count = 0
rejected_count = 0

try:
    # Create RUNNING log
    with get_db_connection() as conn:
        with conn.cursor() as cur:
            cur.execute(
                """
                INSERT INTO pipeline_run_log (
                    pipeline_name, status
                )
                VALUES (%s, 'RUNNING')
                RETURNING run_id;
                """,
                (PIPELINE_NAME,)
            )
            run_id = cur.fetchone()[0]

    print(f"Pipeline Run ID: {run_id}")

    # Execute pipeline steps
    for step in STEPS:
        print(f"\nRunning: {step}")

        result = subprocess.run(
            [sys.executable, step],
            check=False
        )

        if result.returncode != 0:
            raise RuntimeError(f"Failed at step: {step}")

    status = "SUCCESS"

except Exception as error:
    error_message = str(error)
    print("\nPIPELINE FAILED:", error_message)

finally:
    # Collect counts even if pipeline fails
    bronze_count = count_records(
        "bronze/raw_transactions.csv"
    )
    silver_count = count_records(
        "silver/clean_transactions.csv"
    )
    rejected_count = count_records(
        "silver/quarantine_transactions.csv"
    )

    # Update pipeline log
    if run_id is not None:
        try:
            with get_db_connection() as conn:
                with conn.cursor() as cur:
                    cur.execute(
                        """
                        UPDATE pipeline_run_log
                        SET completed_at = %s,
                            status = %s,
                            bronze_records = %s,
                            silver_records = %s,
                            rejected_records = %s,
                            error_message = %s
                        WHERE run_id = %s;
                        """,
                        (
                            datetime.now(timezone.utc),
                            status,
                            bronze_count,
                            silver_count,
                            rejected_count,
                            error_message,
                            run_id
                        )
                    )

        except Exception as log_error:
            print("Failed to update pipeline log:", log_error)
            status = "FAILED"

    print("\nPipeline Run Summary")
    print("Status:", status)
    print("Bronze records:", bronze_count)
    print("Silver records:", silver_count)
    print("Rejected records:", rejected_count)

    if status == "SUCCESS":
        print("\nPIPELINE COMPLETED SUCCESSFULLY!")
    else:
        print("\nPIPELINE FAILED!")
        sys.exit(1)
