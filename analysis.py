import pandas as pd

# Load dataset
df = pd.read_csv(
    "data/Supermart Grocery Sales - Retail Analytics Dataset.csv"
)

print("\n========== DATASET OVERVIEW ==========")

print("\nDataset Shape:")
print(df.shape)

print("\nColumn Names:")
print(df.columns.tolist())

print("\nFirst 5 Records:")
print(df.head())

print("\nDataset Information:")
df.info()

print("\nMissing Values:")
print(df.isnull().sum())

print("\nDuplicate Records:")
print(df.duplicated().sum())

print("\nCategory Distribution:")
print(df["Category"].value_counts())

print("\nRegion Distribution:")
print(df["Region"].value_counts())

print("\nSales Summary:")
print(df["Sales"].describe())

print("\nProfit Summary:")
print(df["Profit"].describe())