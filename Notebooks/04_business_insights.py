# ==========================================
# RETAIL SALES DATA ANALYSIS
# STEP 7: ADVANCED BUSINESS INSIGHTS
# ==========================================

import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
from pathlib import Path

PROJECT_DIR = Path(__file__).resolve().parents[1]

df = pd.read_csv(
    PROJECT_DIR / "data" / "cleaned_superstore.csv",
    parse_dates=["Order Date", "Ship Date"]
)

output_folder = PROJECT_DIR / "reports"
chart_folder = PROJECT_DIR / "visualizations"

sns.set_theme(style="whitegrid")

print("\n========== ADVANCED BUSINESS INSIGHTS ==========")

# 1. Sales and profit by customer segment
segment_analysis = df.groupby("Segment").agg(
    Total_Sales=("Sales", "sum"),
    Total_Profit=("Profit", "sum"),
    Total_Orders=("Order ID", "nunique")
).sort_values("Total_Sales", ascending=False)

print("\n1. CUSTOMER SEGMENT ANALYSIS")
print(segment_analysis.round(2))

# 2. Identify loss-making product subcategories
subcategory_profit = df.groupby("Sub-Category")["Profit"].sum().sort_values()

print("\n2. LOWEST PROFIT SUBCATEGORIES")
print(subcategory_profit.head(10).round(2))

# 3. Analyse discount impact
df["Discount_Group"] = pd.cut(
    df["Discount"],
    bins=[-0.001, 0, 0.2, 0.4, 0.6, 0.8, 1],
    labels=[
        "No Discount",
        "1%-20%",
        "21%-40%",
        "41%-60%",
        "61%-80%",
        "Above 80%"
    ]
)

discount_analysis = df.groupby(
    "Discount_Group", observed=False
).agg(
    Average_Sales=("Sales", "mean"),
    Average_Profit=("Profit", "mean"),
    Total_Profit=("Profit", "sum"),
    Record_Count=("Profit", "count")
)

print("\n3. DISCOUNT ANALYSIS")
print(discount_analysis.round(2))

# 4. Shipping mode analysis
shipping_analysis = df.groupby("Ship Mode").agg(
    Total_Orders=("Order ID", "nunique"),
    Total_Sales=("Sales", "sum"),
    Total_Profit=("Profit", "sum")
).sort_values("Total_Orders", ascending=False)

print("\n4. SHIPPING MODE ANALYSIS")
print(shipping_analysis.round(2))

# 5. Average shipping duration
df["Shipping_Days"] = (
    df["Ship Date"] - df["Order Date"]
).dt.days

average_shipping_days = df["Shipping_Days"].mean()

print("\n5. SHIPPING PERFORMANCE")
print("Average shipping days:", round(average_shipping_days, 2))

# 6. Save results
segment_analysis.to_csv(
    output_folder / "customer_segment_analysis.csv"
)

subcategory_profit.to_csv(
    output_folder / "subcategory_profit.csv"
)

discount_analysis.to_csv(
    output_folder / "discount_analysis.csv"
)

shipping_analysis.to_csv(
    output_folder / "shipping_analysis.csv"
)

# 7. Customer segment chart
plt.figure(figsize=(9, 5))
sns.barplot(
    data=segment_analysis.reset_index(),
    x="Segment",
    y="Total_Sales"
)
plt.title("Sales by Customer Segment")
plt.tight_layout()
plt.savefig(
    chart_folder / "sales_by_customer_segment.png",
    dpi=300
)
plt.close()

# 8. Discount and average profit chart
plt.figure(figsize=(10, 5))
sns.barplot(
    x=discount_analysis.index.astype(str),
    y=discount_analysis["Average_Profit"].values
)
plt.title("Average Profit by Discount Group")
plt.xlabel("Discount Group")
plt.ylabel("Average Profit")
plt.xticks(rotation=30)
plt.tight_layout()
plt.savefig(
    chart_folder / "profit_by_discount.png",
    dpi=300
)
plt.close()

print("\nBusiness insights saved successfully!")
print("\n========== STEP 7 COMPLETED ==========")
