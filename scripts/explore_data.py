import pandas as pd

print("=" * 60)
print("AMAZON MARKETPLACE DATASET EXPLORATION")
print("=" * 60)

# ----------------------------
# Read Dataset
# ----------------------------
df = pd.read_csv("../data/marketplace_data.csv", encoding="latin1")

# ----------------------------
# Clean Column Names
# ----------------------------
df.columns = (
    df.columns
    .str.strip()
    .str.replace(".", "_", regex=False)
    .str.replace(" ", "_", regex=False)
)

# ----------------------------
# Remove Corrupted Chinese Column
# ----------------------------
for col in df.columns:
    if "è" in col or "å" in col:
        df.drop(columns=[col], inplace=True)

# ----------------------------
# Convert Date Columns
# ----------------------------
df["Order_Date"] = pd.to_datetime(df["Order_Date"])
df["Ship_Date"] = pd.to_datetime(df["Ship_Date"])

# ----------------------------
# Create New Features
# ----------------------------
df["Order_Month"] = df["Order_Date"].dt.month_name()
df["Order_Quarter"] = df["Order_Date"].dt.quarter
df["Order_Weekday"] = df["Order_Date"].dt.day_name()

# ----------------------------
# Dataset Information
# ----------------------------
print("\n1. Dataset Shape")
print(df.shape)

print("\n2. Columns")
print(df.columns.tolist())

print("\n3. Data Types")
print(df.dtypes)

print("\n4. First Five Rows")
print(df.head())

print("\n5. Missing Values")
print(df.isnull().sum())

print("\n6. Duplicate Rows")
print(df.duplicated().sum())

print("\n7. Numerical Summary")
print(df.describe())

print("\n8. Unique Categories")

for column in ["Category", "Region", "Segment"]:
    print(f"\n{column}")
    print(df[column].unique())

# ----------------------------
# Save Cleaned Dataset
# ----------------------------
df.to_csv("../data/marketplace_cleaned.csv", index=False)

print("\n" + "=" * 60)
print("DATA CLEANING COMPLETED SUCCESSFULLY")
print("=" * 60)
print("Cleaned dataset saved as:")
print("../data/marketplace_cleaned.csv")
print("Final Shape:", df.shape)
