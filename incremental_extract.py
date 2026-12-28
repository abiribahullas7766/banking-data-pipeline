
import os
import csv
from db_config import get_db_connection

STATE_FILE = "last_transaction_id.txt"
OUTPUT_FILE = "bronze/raw_transactions.csv"

# Read previous watermark
with open(STATE_FILE, "r") as file:
    last_id = int(file.read().strip())

# Read existing transaction IDs from Bronze
existing_ids = set()

if os.path.exists(OUTPUT_FILE):
    with open(OUTPUT_FILE, "r", encoding="utf-8") as file:
        reader = csv.DictReader(file)
        existing_ids = {
            row["transaction_id"] for row in reader
        }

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
WHERE transaction_id > %s
ORDER BY transaction_id;
"""

# Use shared database connection
with get_db_connection() as conn:
    with conn.cursor() as cur:
        cur.execute(query, (last_id,))
        rows = cur.fetchall()
        columns = [col.name for col in cur.description]

# Remove records already present in Bronze
new_rows = [
    row for row in rows
    if str(row[0]) not in existing_ids
]

# Append only new records
if new_rows:
    with open(
        OUTPUT_FILE, "a",
        newline="", encoding="utf-8"
    ) as file:

        writer = csv.writer(file)

        if os.path.getsize(OUTPUT_FILE) == 0:
            writer.writerow(columns)

        writer.writerows(new_rows)

# Update watermark after successful file writing
if rows:
    new_watermark = max(row[0] for row in rows)

    with open(STATE_FILE, "w") as file:
        file.write(str(new_watermark))

print("Previous watermark:", last_id)
print("Records fetched:", len(rows))
print("New records inserted:", len(new_rows))
print("Duplicate records skipped:", len(rows) - len(new_rows))
