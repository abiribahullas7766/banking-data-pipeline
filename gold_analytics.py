import csv
from collections import defaultdict
from decimal import Decimal
from datetime import datetime

SOURCE = "silver/clean_transactions.csv"
TARGET = "gold/daily_transaction_summary.csv"

daily_summary = defaultdict(
    lambda: {"count": 0, "amount": Decimal("0.00")}
)

with open(SOURCE, "r", encoding="utf-8") as file:
    reader = csv.DictReader(file)

    for row in reader:
        date = datetime.fromisoformat(
            row["created_at"]
        ).date().isoformat()

        daily_summary[date]["count"] += 1
        daily_summary[date]["amount"] += Decimal(row["amount"])

with open(TARGET, "w", newline="", encoding="utf-8") as file:
    writer = csv.writer(file)

    writer.writerow([
        "transaction_date",
        "total_transactions",
        "total_amount"
    ])

    for date, data in sorted(daily_summary.items()):
        writer.writerow([
            date,
            data["count"],
            data["amount"]
        ])

print("Gold analytics created!")
print("Total days:", len(daily_summary))