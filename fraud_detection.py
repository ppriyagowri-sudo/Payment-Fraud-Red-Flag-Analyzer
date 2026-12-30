import pandas as pd

df = pd.read_csv("payment_transactions.csv")

df["timestamp"] = pd.to_datetime(df["timestamp"])

df["risk_score"] = 0

# High transaction amount
df.loc[df["amount"] > 80000, "risk_score"] += 25

# Multiple failed attempts
df.loc[df["failed_attempts"] >= 4, "risk_score"] += 20

# Late-night transactions
df.loc[df["timestamp"].dt.hour < 5, "risk_score"] += 10

# Medium transaction amount
df.loc[
    (df["amount"] > 50000) &
    (df["amount"] <= 80000),
    "risk_score"
] += 15

# Risk classification
def classify_risk(score):
    if score >= 40:
        return "High"
    elif score >= 20:
        return "Medium"
    else:
        return "Low"

df["risk_level"] = df["risk_score"].apply(classify_risk)

df.to_csv("analyzed_transactions.csv", index=False)

print("===== FRAUD RISK ANALYSIS =====")
print(df["risk_level"].value_counts())

print("\nHigh Risk Transactions:")
print(df[df["risk_level"] == "High"].head())

print("\nAnalysis completed successfully!")