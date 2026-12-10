import csv
import random

# 1. GENERATE REALISTIC UPI TRANSACTION LOGS (300 Transactions)
random.seed(101)
cities = ["Hyderabad", "Bengaluru", "Mumbai", "Delhi", "Pune", "Chennai"]
merchants = ["Grocery Store", "Food Delivery", "Electronics", "Fuel Station", "Peer Transfer", "Luxury Retail"]

transactions = []
for i in range(1, 301):
    txn_id = f"UPI-{90000 + i}"
    user_id = f"USR-{random.randint(101, 140)}"  # 40 active users
    city = random.choice(cities)
    merchant = random.choice(merchants)
    hour = random.randint(0, 23)  # 0 = midnight, 23 = 11 PM
    
    # Normal UPI transactions are usually small (INR 50 to 4,500)
    amount = round(random.uniform(50, 4500), 2)
    
    # Inject ~8% realistic suspicious anomalies (high value or odd hours)
    if i % 14 == 0:
        amount = round(random.uniform(25000, 85000), 2)
        hour = random.choice([1, 2, 3, 4])  # Late night transfer
    elif i % 22 == 0:
        amount = round(random.uniform(45000, 95000), 2)
        
    transactions.append({
        "Txn_ID": txn_id,
        "User_ID": user_id,
        "City": city,
        "Merchant": merchant,
        "Hour": hour,
        "Amount_INR": amount
    })

# 2. RULE-BASED FRAUD SCORING ENGINE (Core Logic)
flagged_txns = []
city_fraud_counts = {}
total_volume = 0
flagged_volume = 0

for txn in transactions:
    total_volume += txn["Amount_INR"]
    risk_score = 0
    reasons = []

    # Rule 1: High-value transaction above INR 20,000
    if txn["Amount_INR"] > 20000:
        risk_score += 50
        reasons.append("High Amount (>20k)")

    # Rule 2: Late-night activity between 12 AM and 4 AM
    if 0 <= txn["Hour"] <= 4:
        risk_score += 30
        reasons.append("Odd Hour (12AM-4AM)")

    # Rule 3: High-risk merchant category for large transfers
    if txn["Merchant"] in ["Luxury Retail", "Peer Transfer"] and txn["Amount_INR"] > 10000:
        risk_score += 25
        reasons.append("High-Risk Merchant")

    # Classify transaction if risk score reaches 50 or above
    if risk_score >= 50:
        txn["Risk_Score"] = risk_score
        txn["Flag_Reason"] = " + ".join(reasons)
        flagged_txns.append(txn)
        flagged_volume += txn["Amount_INR"]
        
        city = txn["City"]
        city_fraud_counts[city] = city_fraud_counts.get(city, 0) + 1

# 3. PRINT ANALYTICAL SUMMARY
fraud_rate = (len(flagged_txns) / len(transactions)) * 100

print("=== UPI TRANSACTION FRAUD ANALYSIS ===")
print(f"Total Transactions Analyzed : {len(transactions)}")
print(f"Total Transaction Volume    : INR {total_volume:,.2f}")
print(f"Suspicious Txns Flagged     : {len(flagged_txns)} ({fraud_rate:.1f}%)")
print(f"Amount Blocked / Flagged    : INR {flagged_volume:,.2f}\n")

print("--- Suspicious Alerts by City ---")
for city, count in sorted(city_fraud_counts.items(), key=lambda x: x[1], reverse=True):
    print(f"{city:<12} : {count} alerts")

print("\n--- Top 5 Highest-Risk Transactions ---")
top_5 = sorted(flagged_txns, key=lambda x: x["Amount_INR"], reverse=True)[:5]
for t in top_5:
    print(f"{t['Txn_ID']} | {t['User_ID']} | INR {t['Amount_INR']:>9,.2f} | {t['City']:<10} | {t['Flag_Reason']}")

# 4. EXPORT FLAGGED ALERTS TO CSV
with open("flagged_upi_transactions.csv", "w", newline="") as file:
    fieldnames = ["Txn_ID", "User_ID", "City", "Merchant", "Hour", "Amount_INR", "Risk_Score", "Flag_Reason"]
    writer = csv.DictWriter(file, fieldnames=fieldnames)
    writer.writeheader()
    writer.writerows(flagged_txns)

print("\nSaved 'flagged_upi_transactions.csv' successfully.")