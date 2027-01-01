# ==========================================
# RETAIL SALES DATA ANALYSIS
# STEP 5: DATA CLEANING
# ==========================================

import pandas as pd
from pathlib import Path

# Find the main project folder
PROJECT_DIR = Path(__file__).resolve().parents[1]

# Load original dataset
file_path = PROJECT_DIR / "data" / "Sample_Superstore.xls"

df = pd.read_excel(file_path, engine="xlrd")

print("\n========== DATA CLEANING STARTED ==========")

# 1. Original dataset information
print("\nOriginal dataset shape:", df.shape)

# 2. Remove unnecessary spaces from text columns
text_columns = df.select_dtypes(include=["object", "str"]).columns

for column in text_columns:
    df[column] = df[column].str.strip()

print("\nUnnecessary spaces removed.")

# 3. Check duplicate records
duplicates = df.duplicated().sum()

print("\nDuplicate records found:", duplicates)

df = df.drop_duplicates()

# 4. Check missing values
print("\nMissing values:")
print(df.isnull().sum())

# 5. Check invalid numerical values
print("\nChecking numerical values...")

print("Negative sales:", (df["Sales"] < 0).sum())
print("Zero or negative quantity:", (df["Quantity"] <= 0).sum())
print("Invalid discounts:",
      ((df["Discount"] < 0) | (df["Discount"] > 1)).sum())

# 6. Check date consistency
print("\nChecking dates...")

invalid_dates = (df["Ship Date"] < df["Order Date"]).sum()

print("Shipping dates before order dates:", invalid_dates)

# 7. Check negative profits
negative_profits = (df["Profit"] < 0).sum()

print("\nRecords with negative profit:", negative_profits)

# Negative profit is valid business data.
# We will retain these records.

# 8. Save cleaned dataset
output_path = PROJECT_DIR / "data" / "cleaned_superstore.csv"

df.to_csv(output_path, index=False)

print("\nCleaned dataset saved successfully!")

print("Final dataset shape:", df.shape)

print("\n========== DATA CLEANING COMPLETED ==========")
