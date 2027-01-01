import streamlit as st
import pandas as pd
from pathlib import Path

# Dashboard configuration
st.set_page_config(
    page_title="Retail Sales Dashboard",
    page_icon="📊",
    layout="wide"
)

# Load dataset
PROJECT_DIR = Path(__file__).resolve().parent
file_path = PROJECT_DIR / "data" / "cleaned_superstore.csv"

@st.cache_data
def load_data():
    data = pd.read_csv(
        file_path,
        parse_dates=["Order Date", "Ship Date"]
    )
    return data

df = load_data()

# Dashboard heading
st.title("📊 Retail Sales Analytics Dashboard")
st.caption("Interactive business performance analysis")

st.divider()

# Sidebar filters
st.sidebar.header("Dashboard Filters")

regions = st.sidebar.multiselect(
    "Select Region",
    options=sorted(df["Region"].dropna().unique()),
    default=sorted(df["Region"].dropna().unique())
)

categories = st.sidebar.multiselect(
    "Select Category",
    options=sorted(df["Category"].dropna().unique()),
    default=sorted(df["Category"].dropna().unique())
)

filtered_df = df[
    (df["Region"].isin(regions)) &
    (df["Category"].isin(categories))
].copy()

# KPI calculations
total_sales = filtered_df["Sales"].sum()
total_profit = filtered_df["Profit"].sum()
total_orders = filtered_df["Order ID"].nunique()
total_customers = filtered_df["Customer ID"].nunique()

st.subheader("Business Performance")

col1, col2, col3, col4 = st.columns(4)

col1.metric("Total Sales", f"{total_sales:,.2f}")
col2.metric("Total Profit", f"{total_profit:,.2f}")
col3.metric("Unique Orders", f"{total_orders:,}")
col4.metric("Unique Customers", f"{total_customers:,}")

st.divider()

# Sales by category
st.subheader("Sales by Category")

category_sales = filtered_df.groupby("Category")["Sales"].sum()

st.bar_chart(category_sales)

# Profit by region
st.subheader("Profit by Region")

region_profit = filtered_df.groupby("Region")["Profit"].sum()

st.bar_chart(region_profit)

# Monthly sales trend
st.subheader("Monthly Sales Trend")

filtered_df["Month"] = (
    filtered_df["Order Date"].dt.to_period("M").astype(str)
)

monthly_sales = filtered_df.groupby("Month")["Sales"].sum()

st.line_chart(monthly_sales)

# Top 10 products
st.subheader("Top 10 Products by Sales")

top_products = (
    filtered_df.groupby("Product Name")["Sales"]
    .sum()
    .sort_values(ascending=False)
    .head(10)
)

st.bar_chart(top_products)

# Customer segment analysis
st.subheader("Sales by Customer Segment")

segment_sales = filtered_df.groupby("Segment")["Sales"].sum()

st.bar_chart(segment_sales)

# Detailed data
with st.expander("View Sales Dataset"):
    st.dataframe(filtered_df, use_container_width=True)

st.divider()

st.caption("Retail Sales Data Analysis | Python, Pandas and Streamlit")
