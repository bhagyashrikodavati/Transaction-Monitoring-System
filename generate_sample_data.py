
import csv
from datetime import datetime, timedelta

headers = [
    "transaction_id",
    "customer_id",
    "timestamp",
    "amount",
    "channel",
    "status"
]

transactions = []

start_time = datetime(2026, 12, 13, 9, 0, 0)

# Create 96 normal transactions
for i in range(1, 97):

    transactions.append({
        "transaction_id": f"T{i:03}",
        "customer_id": f"C{i:03}",
        "timestamp": start_time + timedelta(minutes=i * 10),
        "amount": 500 + (i * 100),
        "channel": "UPI" if i % 2 == 0 else "CARD",
        "status": "Success"
    })

# Add 3 repeated transactions
for i in range(97, 100):

    transactions.append({
        "transaction_id": f"T{i:03}",
        "customer_id": "C200",
        "timestamp": start_time + timedelta(hours=2, minutes=i - 97),
        "amount": 1000,
        "channel": "UPI",
        "status": "Success"
    })

# Add 3 failed transactions
for i in range(100, 103):

    transactions.append({
        "transaction_id": f"T{i:03}",
        "customer_id": "C201",
        "timestamp": start_time + timedelta(hours=3, minutes=i - 100),
        "amount": 2000,
        "channel": "CARD",
        "status": "Failed"
    })

# Add 3 large transactions
for i in range(103, 106):

    transactions.append({
        "transaction_id": f"T{i:03}",
        "customer_id": f"C{i:03}",
        "timestamp": start_time + timedelta(hours=4, minutes=i - 103),
        "amount": 50000 + i,
        "channel": "NETBANKING",
        "status": "Success"
    })

with open("transactions.csv", "w", newline="") as file:

    writer = csv.DictWriter(file, fieldnames=headers)

    writer.writeheader()

    for transaction in transactions:

        transaction["timestamp"] = transaction["timestamp"].strftime(
            "%Y-%m-%d %H:%M:%S"
        )

        writer.writerow(transaction)

print("105 sample transactions created successfully!")
