# ==========================================
# RETAIL SALES DATA ANALYSIS
# STEP 4: UNDERSTANDING THE DATASET
# ==========================================

import pandas as pd

# Step 1: Load the dataset
df = pd.read_excel("data/Sample_Superstore.xls", engine="xlrd")

print("\n========== DATASET LOADED SUCCESSFULLY ==========\n")

# Step 2: Display first 5 records
print("FIRST 5 RECORDS:")
print(df.head())

# Step 3: Display number of rows and columns
print("\nDATASET SHAPE:")
print(df.shape)

# Step 4: Display column names
print("\nCOLUMN NAMES:")
print(df.columns.tolist())

# Step 5: Display data types
print("\nDATA TYPES:")
print(df.dtypes)

# Step 6: Dataset information
print("\nDATASET INFORMATION:")
df.info()

# Step 7: Statistical summary
print("\nSTATISTICAL SUMMARY:")
print(df.describe())

# Step 8: Check missing values
print("\nMISSING VALUES:")
print(df.isnull().sum())

# Step 9: Check duplicate records
print("\nDUPLICATE RECORDS:")
print(df.duplicated().sum())

print("\n========== DATA UNDERSTANDING COMPLETED ==========")
