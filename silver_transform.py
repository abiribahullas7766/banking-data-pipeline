
import csv
from decimal import Decimal, InvalidOperation

SOURCE = "bronze/raw_transactions.csv"
TARGET = "silver/clean_transactions.csv"
QUARANTINE = "silver/quarantine_transactions.csv"

clean_rows = []
rejected_rows = []

with open(SOURCE, "r", encoding="utf-8") as file:
    reader = csv.DictReader(file)

    for row in reader:
        try:
            amount = Decimal(row["amount"])

            if amount <= 0:
                raise ValueError("Invalid amount")

            if row["status"] != "SUCCESS":
                raise ValueError("Invalid transaction status")

            if row["from_account_id"] == row["to_account_id"]:
                raise ValueError("Same sender and receiver")

            if not row["idempotency_key"].strip():
                raise ValueError("Missing idempotency key")

            clean_rows.append(row)

        except (ValueError, KeyError, InvalidOperation) as error:
            rejected_rows.append({
                **row,
                "rejection_reason": str(error)
            })

# Save clean records
if clean_rows:
    with open(TARGET, "w", newline="", encoding="utf-8") as file:
        writer = csv.DictWriter(
            file,
            fieldnames=clean_rows[0].keys()
        )
        writer.writeheader()
        writer.writerows(clean_rows)

# Save rejected records
if rejected_rows:
    with open(QUARANTINE, "w", newline="", encoding="utf-8") as file:
        writer = csv.DictWriter(
            file,
            fieldnames=rejected_rows[0].keys()
        )
        writer.writeheader()
        writer.writerows(rejected_rows)

print("Clean records:", len(clean_rows))
print("Rejected records:", len(rejected_rows))
print("Silver file:", TARGET)
print("Quarantine file:", QUARANTINE)
