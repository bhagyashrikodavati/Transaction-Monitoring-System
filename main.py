
import csv
import math
from datetime import datetime

from fraud_rules import check_transactions
from reports import generate_reports


transactions = []
invalid_records = []
transaction_ids = set()

required_columns = [
    "transaction_id",
    "customer_id",
    "timestamp",
    "amount",
    "channel",
    "status"
]

# READ AND VALIDATE CSV FILE

try:

    with open("transactions.csv", "r", newline="") as file:

        reader = csv.DictReader(file)

        if not reader.fieldnames or not all(
            column in reader.fieldnames
            for column in required_columns
        ):
            raise ValueError("CSV file has incorrect column headings")

        for row_number, row in enumerate(reader, start=2):

            try:

                transaction_id = row["transaction_id"].strip()
                customer_id = row["customer_id"].strip()
                timestamp_text = row["timestamp"].strip()
                amount = float(row["amount"])
                channel = row["channel"].strip().upper()
                status = row["status"].strip().lower()

                if not transaction_id or not customer_id:
                    raise ValueError("Missing transaction or customer ID")

                if transaction_id in transaction_ids:
                    raise ValueError("Duplicate transaction ID")

                if not math.isfinite(amount) or amount <= 0:
                    raise ValueError("Invalid transaction amount")

                if channel not in ["UPI", "CARD", "NETBANKING"]:
                    raise ValueError("Invalid transaction channel")

                if status not in ["success", "failed"]:
                    raise ValueError("Invalid transaction status")

                # Timestamp is optional
                if timestamp_text:

                    timestamp = datetime.strptime(
                        timestamp_text,
                        "%Y-%m-%d %H:%M:%S"
                    )

                else:
                    timestamp = None

                transaction = {
                    "transaction_id": transaction_id,
                    "customer_id": customer_id,
                    "timestamp": timestamp,
                    "amount": amount,
                    "channel": channel,
                    "status": status
                }

                transactions.append(transaction)
                transaction_ids.add(transaction_id)

            except (ValueError, TypeError, AttributeError, KeyError) as error:

                invalid_records.append({
                    "row_number": row_number,
                    "reason": str(error),
                    "record": row
                })

except (FileNotFoundError, ValueError) as error:

    print("Input file error:", error)
    raise SystemExit


# RUN MONITORING RULES

alerts = check_transactions(transactions)


# DISPLAY RESULTS

print("\n========================================")
print("   TRANSACTION MONITORING SYSTEM")
print("========================================")

print("\nTotal valid transactions:", len(transactions))
print("Total invalid records:", len(invalid_records))
print("Total alerts generated:", len(alerts))


print("\n========== TRANSACTION REVIEW QUEUE ==========")

if alerts:

    for alert in alerts:

        print("\nTransaction ID:", alert["transaction_id"])
        print("Customer ID:", alert["customer_id"])
        print("Amount: Rs.", alert["amount"])
        print("Alert Reason:", alert["reason"])
        print("Priority:", alert["priority"])

else:

    print("No alerts found.")


# CUSTOMER SUMMARY

print("\n========== CUSTOMER ALERT SUMMARY ==========")

customer_counts = {}

for alert in alerts:

    customer = alert["customer_id"]

    customer_counts[customer] = (
        customer_counts.get(customer, 0) + 1
    )

if customer_counts:

    for customer, count in customer_counts.items():

        print(customer, ":", count, "alerts")

else:

    print("No customer alerts.")


# INVALID RECORDS

print("\n========== INVALID RECORD REPORT ==========")

if invalid_records:

    for record in invalid_records:

        print(
            "Row:", record["row_number"],
            "| Reason:", record["reason"]
        )

else:

    print("No invalid records found.")


# SAVE ALL REPORTS

generate_reports(alerts, invalid_records)


print("\n========================================")
print("       PROCESS COMPLETED SUCCESSFULLY")
print("========================================")
