
import csv
import os


def generate_reports(alerts, invalid_records):

    os.makedirs("output", exist_ok=True)

    # 1. Transaction review queue

    with open("output/review_queue.csv", "w", newline="") as file:

        fields = [
            "transaction_id",
            "customer_id",
            "amount",
            "reason",
            "priority"
        ]

        writer = csv.DictWriter(file, fieldnames=fields)

        writer.writeheader()

        for alert in alerts:
            writer.writerow(alert)

    # 2. Customer-wise alert summary

    customer_counts = {}

    for alert in alerts:

        customer = alert["customer_id"]

        customer_counts[customer] = (
            customer_counts.get(customer, 0) + 1
        )

    with open("output/customer_summary.csv", "w", newline="") as file:

        writer = csv.writer(file)

        writer.writerow(["Customer ID", "Total Alerts"])

        for customer, count in customer_counts.items():

            writer.writerow([customer, count])

    # 3. Rule-wise summary

    rule_counts = {}

    for alert in alerts:

        reason = alert["reason"]

        rule_counts[reason] = rule_counts.get(reason, 0) + 1

    with open("output/rule_summary.csv", "w", newline="") as file:

        writer = csv.writer(file)

        writer.writerow(["Rule", "Total Alerts"])

        for reason, count in rule_counts.items():

            writer.writerow([reason, count])

    # 4. Invalid record report

    with open("output/invalid_records.csv", "w", newline="") as file:

        fields = ["row_number", "reason", "record"]

        writer = csv.DictWriter(file, fieldnames=fields)

        writer.writeheader()

        for record in invalid_records:

            writer.writerow(record)

    print("\nAll reports saved inside output folder!")
