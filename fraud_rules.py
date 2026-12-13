
# Fraud Detection Rules

LARGE_AMOUNT_LIMIT = 25000
REPEAT_TRANSACTION_LIMIT = 3
TIME_WINDOW_MINUTES = 5
FAILED_TRANSACTION_LIMIT = 3


def check_transactions(transactions):

    alerts = []
    alert_tracker = set()

    # RULE 1: Large Transaction Detection
    for transaction in transactions:

        if transaction["amount"] >= LARGE_AMOUNT_LIMIT:

            alert_key = (
                transaction["transaction_id"],
                "Large Transaction"
            )

            if alert_key not in alert_tracker:

                alerts.append({
                    "transaction_id": transaction["transaction_id"],
                    "customer_id": transaction["customer_id"],
                    "amount": transaction["amount"],
                    "reason": "Large Transaction",
                    "priority": "Medium"
                })

                alert_tracker.add(alert_key)

    # RULE 2: Repeated Transactions Within 5 Minutes
    customer_transactions = {}

    for transaction in transactions:

        customer_id = transaction["customer_id"]

        if customer_id not in customer_transactions:
            customer_transactions[customer_id] = []

        customer_transactions[customer_id].append(transaction)

    for customer_id, records in customer_transactions.items():

        records.sort(key=lambda x: x["timestamp"])

        for i in range(len(records)):

            count = 0
            start_time = records[i]["timestamp"]

            for j in range(i, len(records)):

                time_difference = (
                    records[j]["timestamp"] - start_time
                ).total_seconds() / 60

                if time_difference <= TIME_WINDOW_MINUTES:
                    count += 1
                else:
                    break

            if count >= REPEAT_TRANSACTION_LIMIT:

                for transaction in records[i:i + count]:

                    alert_key = (
                        transaction["transaction_id"],
                        "Repeated Transactions"
                    )

                    if alert_key not in alert_tracker:

                        alerts.append({
                            "transaction_id": transaction["transaction_id"],
                            "customer_id": transaction["customer_id"],
                            "amount": transaction["amount"],
                            "reason": "Repeated Transactions",
                            "priority": "Medium"
                        })

                        alert_tracker.add(alert_key)

    # RULE 3: Multiple Failed Transactions
    failed_transactions = {}

    for transaction in transactions:

        if transaction["status"].lower() == "failed":

            customer_id = transaction["customer_id"]

            if customer_id not in failed_transactions:
                failed_transactions[customer_id] = []

            failed_transactions[customer_id].append(transaction)

    for customer_id, records in failed_transactions.items():

        if len(records) >= FAILED_TRANSACTION_LIMIT:

            for transaction in records:

                alert_key = (
                    transaction["transaction_id"],
                    "Multiple Failed Transactions"
                )

                if alert_key not in alert_tracker:

                    alerts.append({
                        "transaction_id": transaction["transaction_id"],
                        "customer_id": transaction["customer_id"],
                        "amount": transaction["amount"],
                        "reason": "Multiple Failed Transactions",
                        "priority": "High"
                    })

                    alert_tracker.add(alert_key)

    # Assign final priority
    transaction_reasons = {}

    for alert in alerts:

        transaction_id = alert["transaction_id"]

        if transaction_id not in transaction_reasons:
            transaction_reasons[transaction_id] = set()

        transaction_reasons[transaction_id].add(alert["reason"])

    for alert in alerts:

        transaction_id = alert["transaction_id"]

        if len(transaction_reasons[transaction_id]) >= 2:
            alert["priority"] = "High"

    return alerts
