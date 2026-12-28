import os
import csv
import psycopg

query = """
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

with psycopg.connect(
    host="localhost",
    port=5432,
    dbname="banking_oltp",
    user="postgres",
    password=os.environ["BANKING_DB_PASSWORD"]
) as conn:

    with conn.cursor() as cur:
        cur.execute(query)
        rows = cur.fetchall()

        columns = [col.name for col in cur.description]

        with open(
            "raw_transactions.csv",
            "w",
            newline="",
            encoding="utf-8"
        ) as file:

            writer = csv.writer(file)
            writer.writerow(columns)
            writer.writerows(rows)

        print("Extracted records:", len(rows))
        print("File created: raw_transactions.csv")