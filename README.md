
# Transaction Monitoring & Fraud Alert System

## Project Overview
A Python-based transaction monitoring system that identifies suspicious transaction patterns and generates alerts for analyst review.

## Features
- Detects large transactions (₹25,000 and above).
- Identifies repeated transactions within 5 minutes.
- Detects multiple failed transactions by a customer.
- Assigns alert priorities.
- Generates customer-wise alert summaries.
- Creates transaction review and invalid-record reports.

## Technologies Used
- Python
- CSV File Handling
- Date and Time Handling
- Lists, Dictionaries and Sets
- Functions and Conditional Statements

## Project Files
- main.py - Main program
- fraud_rules.py - Fraud detection rules
- reports.py - Report generation
- generate_sample_data.py - Sample data generation
- transactions.csv - Sample transaction data
- output - Generated reports

## How to Run

1. Generate sample transactions:
   python generate_sample_data.py

2. Run the application:
   python main.py

## Generated Reports
- Review Queue
- Customer Summary
- Rule Summary
- Invalid Records Report

## Important Note
This system identifies suspicious transactions for further investigation. An alert does not confirm fraudulent activity.

## Author
Bhagyashri Kodavati
