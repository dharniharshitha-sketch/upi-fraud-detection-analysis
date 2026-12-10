# UPI Digital Payment Fraud Detection & Risk Scoring

A lightweight Python data analysis project that simulates 300 UPI transactions and applies a rule-based risk scoring engine to detect suspicious transfers, odd-hour anomalies, and high-value fraud patterns.

## How the Risk Engine Works
Each transaction is evaluated against three business rules to assign a cumulative `Risk_Score`:
1. **High-Value Threshold (+50 pts):** Flags transfers exceeding `INR 20,000`.
2. **Odd-Hour Activity (+30 pts):** Flags transactions occurring between `12:00 AM` and `4:00 AM`.
3. **Merchant Category Risk (+25 pts):** Flags large transfers (`> INR 10,000`) in `Peer Transfer` or `Luxury Retail` categories.

Transactions scoring **50 points or higher** are quarantined and exported to `flagged_upi_transactions.csv` for compliance review.

## Tech Stack
- **Python 3** (Zero external dependencies—uses built-in `csv` and `random` modules)
- **Data Structures:** Dictionaries, Lists, Lambda Sorting, and Rule-Based Aggregation

## How to Run
```bash
python fraud_analysis.py