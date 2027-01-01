# ==================================================
# RETAIL SALES DATA ANALYSIS
# STEP 6: EXPLORATORY DATA ANALYSIS (EDA)
# ==================================================

import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
from pathlib import Path

# Project folder location
PROJECT_DIR = Path(__file__).resolve().parents[1]

# Load cleaned dataset
file_path = PROJECT_DIR / "data" / "cleaned_superstore.csv"

df = pd.read_csv(file_path, parse_dates=["Order Date", "Ship Date"])

# Create output folder
output_folder = PROJECT_DIR / "visualizations"
output_folder.mkdir(exist_ok=True)

sns.set_theme(style="whitegrid")

print("\n========== RETAIL SALES DATA ANALYSIS ==========")

# 1. Overall business performance
total_sales = df["Sales"].sum()
total_profit = df["Profit"].sum()
total_orders = df["Order ID"].nunique()
total_customers = df["Customer ID"].nunique()

print("\n1. OVERALL BUSINESS PERFORMANCE")
print("Total Sales:", round(total_sales, 2))
print("Total Profit:", round(total_profit, 2))
print("Unique Orders:", total_orders)
print("Unique Customers:", total_customers)

# 2. Sales by category
category_sales = df.groupby("Category")["Sales"].sum().sort_values(
    ascending=False
)

print("\n2. SALES BY CATEGORY")
print(category_sales)

# 3. Profit by region
region_profit = df.groupby("Region")["Profit"].sum().sort_values(
    ascending=False
)

print("\n3. PROFIT BY REGION")
print(region_profit)

# 4. Top 10 products by sales
top_products = df.groupby("Product Name")["Sales"].sum().sort_values(
    ascending=False
).head(10)

print("\n4. TOP 10 PRODUCTS BY SALES")
print(top_products)

# 5. Monthly sales trend
df["Month"] = df["Order Date"].dt.to_period("M").astype(str)

monthly_sales = df.groupby("Month")["Sales"].sum()

print("\n5. MONTHLY SALES TREND")
print(monthly_sales)

# 6. Profit by category
category_profit = df.groupby("Category")["Profit"].sum()

print("\n6. PROFIT BY CATEGORY")
print(category_profit)

# 7. Sales by region
region_sales = df.groupby("Region")["Sales"].sum()

print("\n7. SALES BY REGION")
print(region_sales)

# Save business summary
summary = pd.DataFrame({
    "Metric": [
        "Total Sales",
        "Total Profit",
        "Unique Orders",
        "Unique Customers"
    ],
    "Value": [
        total_sales,
        total_profit,
        total_orders,
        total_customers
    ]
})

summary.to_csv(
    PROJECT_DIR / "reports" / "business_summary.csv",
    index=False
)

# Save analysis results
category_sales.to_csv(
    PROJECT_DIR / "reports" / "sales_by_category.csv"
)

region_profit.to_csv(
    PROJECT_DIR / "reports" / "profit_by_region.csv"
)

top_products.to_csv(
    PROJECT_DIR / "reports" / "top_10_products.csv"
)

# ==================================================
# VISUALIZATIONS
# ==================================================

# Chart 1: Sales by category
plt.figure(figsize=(9, 5))
sns.barplot(x=category_sales.index, y=category_sales.values)
plt.title("Total Sales by Product Category")
plt.xlabel("Category")
plt.ylabel("Sales")
plt.tight_layout()
plt.savefig(output_folder / "sales_by_category.png", dpi=300)
plt.close()

# Chart 2: Profit by region
plt.figure(figsize=(9, 5))
sns.barplot(x=region_profit.index, y=region_profit.values)
plt.title("Total Profit by Region")
plt.xlabel("Region")
plt.ylabel("Profit")
plt.tight_layout()
plt.savefig(output_folder / "profit_by_region.png", dpi=300)
plt.close()

# Chart 3: Monthly sales trend
plt.figure(figsize=(13, 5))
plt.plot(monthly_sales.index, monthly_sales.values, marker="o")
plt.title("Monthly Sales Trend")
plt.xlabel("Month")
plt.ylabel("Sales")
plt.xticks(rotation=90)
plt.tight_layout()
plt.savefig(output_folder / "monthly_sales_trend.png", dpi=300)
plt.close()

# Chart 4: Top 10 products
plt.figure(figsize=(11, 6))
sns.barplot(x=top_products.values, y=top_products.index)
plt.title("Top 10 Products by Sales")
plt.xlabel("Sales")
plt.ylabel("Product")
plt.tight_layout()
plt.savefig(output_folder / "top_10_products.png", dpi=300)
plt.close()

print("\nAnalysis completed successfully!")
print("Business reports saved in reports folder.")
print("Charts saved in visualizations folder.")

print("\n========== EDA COMPLETED ==========")
