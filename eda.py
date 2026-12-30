import pandas as pd

df = pd.read_csv("payment_transactions.csv")

print("===== DATASET OVERVIEW =====")

print("\nTotal Transactions:", len(df))

print("\nDataset Shape:")
print(df.shape)

print("\nMissing Values:")
print(df.isnull().sum())

print("\nDuplicate Transactions:")
print(df.duplicated().sum())

print("\nTransaction Amount Statistics:")
print(df["amount"].describe())

print("\nTransactions by Payment Method:")
print(df["payment_method"].value_counts())

print("\nTransactions by Location:")
print(df["location"].value_counts())

print("\nFailed Payment Attempts:")
print(df["failed_attempts"].value_counts())