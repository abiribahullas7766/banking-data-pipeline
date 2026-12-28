
import csv
import os

from db_config import get_db_connection


OUTPUT_FILE = "bronze/raw_transactions.csv"

QUERY = """
SELECT
    transaction_id,
    from_account_id,
    to_account_id,
    amount,
    status,
    idempotency_key,
    created_at
FROM transactions
ORDER BY transaction_id;
"""


def extract_transactions():

    os.makedirs("bronze", exist_ok=True)

    with get_db_connection() as conn:
        with conn.cursor() as cur:

            cur.execute(QUERY)

            rows = cur.fetchall()
            columns = [col.name for col in cur.description]

    with open(
        OUTPUT_FILE,
        "w",
        newline="",
        encoding="utf-8"
    ) as file:

        writer = csv.writer(file)

        writer.writerow(columns)
        writer.writerows(rows)

    print("Full extraction completed!")
    print("Records extracted:", len(rows))
    print("Output file:", OUTPUT_FILE)


if __name__ == "__main__":
    extract_transactions()
