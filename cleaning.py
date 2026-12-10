import pandas as pd
from pathlib import Path

# --------------------------------
# 1. LOAD DATASET
# --------------------------------

df = pd.read_csv(
    "data/Supermart Grocery Sales - Retail Analytics Dataset.csv"
)

print("Original Dataset Shape:", df.shape)

# --------------------------------
# 2. CHECK AND CLEAN DATA
# --------------------------------

# Remove duplicate records
df = df.drop_duplicates()

# Remove extra spaces from text columns
text_columns = df.select_dtypes(include="object").columns

for col in text_columns:
    df[col] = df[col].str.strip()

# --------------------------------
# 3. CONVERT DATA TYPES
# --------------------------------

# Convert Order Date into datetime
df["Order Date"] = pd.to_datetime(
    df["Order Date"],
    format="mixed",
    dayfirst=True,
    errors="coerce"
)

print("Minimum Date:", df["Order Date"].min())
print("Maximum Date:", df["Order Date"].max())
print("Missing Dates:", df["Order Date"].isna().sum())


# Convert numeric columns
numeric_columns = ["Sales", "Discount", "Profit"]

for col in numeric_columns:
    df[col] = pd.to_numeric(df[col], errors="coerce")

# Remove rows with invalid essential values
df = df.dropna(
    subset=["Order Date", "Sales", "Discount", "Profit"]
)

# --------------------------------
# 4. CREATE NEW COLUMNS
# --------------------------------

df["Year"] = df["Order Date"].dt.year

df["Month"] = df["Order Date"].dt.month

df["Month_Name"] = df["Order Date"].dt.strftime("%B")

df["Year_Month"] = df["Order Date"].dt.to_period("M").astype(str)

# --------------------------------
# 5. CHECK REGIONAL DATA
# --------------------------------

print("\nRegion Distribution:")
print(df["Region"].value_counts())

print("\nNorth Region Records:")
print(df[df["Region"] == "North"])

# --------------------------------
# 6. FINAL DATASET CHECK
# --------------------------------

print("\nCleaned Dataset Shape:", df.shape)

print("\nMissing Values:")
print(df.isnull().sum())

print("\nDate Range:")
print(df["Order Date"].min())
print(df["Order Date"].max())

# --------------------------------
# 7. SAVE CLEANED DATASET
# --------------------------------

Path("data").mkdir(exist_ok=True)

df.to_csv(
    "data/supermart_cleaned.csv",
    index=False
)

print("\nCleaned dataset saved successfully!")