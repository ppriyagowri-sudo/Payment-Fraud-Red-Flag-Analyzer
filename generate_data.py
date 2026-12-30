import pandas as pd
import random
from datetime import datetime, timedelta

random.seed(42)

data = []

for i in range(1, 1001):
    data.append({
        "transaction_id": f"TXN{i:04d}",
        "customer_id": f"C{random.randint(1, 200):03d}",
        "amount": random.randint(100, 100000),
        "timestamp": (
            datetime(2026, 1, 1) +
            timedelta(minutes=random.randint(0, 43200))
        ).strftime("%Y-%m-%d %H:%M:%S"),
        "location": random.choice([
            "Bengaluru", "Mumbai", "Delhi",
            "Chennai", "Hyderabad"
        ]),
        "payment_method": random.choice([
            "UPI", "Credit Card", "Debit Card"
        ]),
        "failed_attempts": random.randint(0, 5)
    })

df = pd.DataFrame(data)

df.to_csv("payment_transactions.csv", index=False)

print("Dataset created successfully!")
print(df.head())