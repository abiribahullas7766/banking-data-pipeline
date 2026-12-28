
import csv
import sys
from decimal import Decimal, InvalidOperation


def read_csv(path):
    with open(path, "r", encoding="utf-8") as file:
        return list(csv.DictReader(file))


try:
    bronze = read_csv("bronze/raw_transactions.csv")
    silver = read_csv("silver/clean_transactions.csv")
    gold = read_csv("gold/daily_transaction_summary.csv")

    # 1. Record count validation
    count_check = len(bronze) == len(silver)

    # 2. Duplicate transaction validation
    ids = [row["transaction_id"] for row in silver]
    duplicate_check = len(ids) == len(set(ids))

    # 3. Positive amount validation
    amount_check = all(
        Decimal(row["amount"]) > 0
        for row in silver
    )

    # 4. Transaction status validation
    status_check = all(
        row["status"] == "SUCCESS"
        for row in silver
    )

    # 5. Required field validation
    required_fields_check = all(
        all(row[field].strip() for field in [
            "transaction_id",
            "from_account_id",
            "to_account_id",
            "amount",
            "status",
            "idempotency_key"
        ])
        for row in silver
    )

    # 6. Gold reconciliation
    silver_total = sum(
        (Decimal(row["amount"]) for row in silver),
        Decimal("0.00")
    )

    gold_total = sum(
        (Decimal(row["total_amount"]) for row in gold),
        Decimal("0.00")
    )

    reconciliation_check = silver_total == gold_total

    checks = {
        "Record count": count_check,
        "Duplicate check": duplicate_check,
        "Positive amount": amount_check,
        "Transaction status": status_check,
        "Required fields": required_fields_check,
        "Gold reconciliation": reconciliation_check
    }

    print("\n===== DATA QUALITY REPORT =====")

    for name, passed in checks.items():
        print(f"{name}: {'PASS' if passed else 'FAIL'}")

    if all(checks.values()):
        print("\nOverall: PASS")
        print("All data quality checks passed.")
    else:
        print("\nOverall: FAIL")
        print("Pipeline must stop. Data quality issue detected.")
        sys.exit(1)

except (FileNotFoundError, KeyError, ValueError,
        InvalidOperation, csv.Error) as error:

    print("\nDATA QUALITY CHECK FAILED!")
    print("Reason:", error)
    sys.exit(1)
