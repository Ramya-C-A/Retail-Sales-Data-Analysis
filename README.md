# Retail Sales Data Analysis and Interactive Business Intelligence Dashboard

## Project Overview

This project focuses on analysing retail sales data using Python to identify business trends, understand customer purchasing behaviour, evaluate product performance, and generate actionable business insights.

The project includes data cleaning, exploratory data analysis (EDA), statistical analysis, data visualisation, and an interactive dashboard developed using Streamlit.

## Project Objectives

- Analyse overall sales and profit performance.
- Identify the highest-performing product categories.
- Evaluate regional sales and profitability.
- Analyse customer segments and purchasing patterns.
- Identify loss-making product subcategories.
- Examine the relationship between discounts and profitability.
- Analyse monthly sales trends and shipping performance.
- Present business insights through an interactive dashboard.

## Technologies and Tools

- Python
- Pandas
- NumPy
- Matplotlib
- Seaborn
- Streamlit
- Excel and CSV
- Visual Studio Code
- GitHub

## Dataset Description

The project uses a sample retail Superstore dataset containing 10,194 sales records and 21 columns.

The dataset includes customer details, order information, product categories, geographical information, sales, quantity, discount, and profit.

## Project Workflow

### 1. Data Loading and Understanding
- Imported the dataset using Pandas.
- Examined dataset dimensions and column names.
- Checked data types, missing values, and duplicate records.

### 2. Data Cleaning
- Removed unnecessary spaces from text fields.
- Checked duplicate records.
- Validated numerical values and date consistency.
- Exported the cleaned dataset for further analysis.

### 3. Exploratory Data Analysis
- Calculated total sales and profit.
- Analysed sales by product category.
- Examined regional sales and profitability.
- Identified the top 10 products by sales.
- Analysed monthly sales trends.

### 4. Advanced Business Analysis
- Analysed customer segments.
- Identified loss-making product subcategories.
- Examined discount groups and profitability.
- Evaluated shipping methods and average shipping duration.

### 5. Data Visualisation
Created visualisations using Matplotlib and Seaborn to communicate important business findings.

### 6. Interactive Dashboard
Developed a Streamlit dashboard featuring:
- Total Sales KPI
- Total Profit KPI
- Unique Orders KPI
- Unique Customers KPI
- Region filters
- Category filters
- Sales by category
- Profit by region
- Monthly sales trends
- Top 10 products
- Customer segment analysis
- Detailed dataset view

## Key Business Insights

- Total sales: 2,326,534.35
- Total profit: 292,296.81
- Unique orders: 5,111
- Unique customers: 804
- Technology was the highest-selling product category.
- West region generated the highest profit.
- Consumer segment contributed the highest sales.
- Tables recorded the largest subcategory loss.
- Average shipping duration was approximately 3.96 days.
- Higher discount groups showed lower average profitability in this dataset.

## Project Structure

```text
Retail-Sales-Data-Analysis/
│
├── data/
├── notebooks/
│   ├── 01_data_understanding.py
│   ├── 02_data_cleaning.py
│   ├── 03_exploratory_data_analysis.py
│   └── 04_business_insights.py
│
├── reports/
├── visualizations/
├── Screenshots/
│
├── dashboard.py
├── requirements.txt
├── .gitignore
└── README.md
```

## How to Run the Project

### Step 1: Clone the repository

```bash
git clone YOUR_GITHUB_REPOSITORY_URL
```

### Step 2: Navigate to the project folder

```bash
cd Retail-Sales-Data-Analysis
```

### Step 3: Install dependencies

```bash
python -m pip install -r requirements.txt
```

### Step 4: Run the Streamlit dashboard

```bash
python -m streamlit run dashboard.py
```

### Step 5: Open the dashboard

Open the local URL displayed in the terminal, usually:

```text
http://localhost:8501
```

## Dashboard Screenshots

Dashboard overview, interactive filters, and analysis visualisations are available in the `Screenshots` and `visualizations` folders.

## Skills Demonstrated

- Python Programming
- Data Cleaning and Preprocessing
- Exploratory Data Analysis
- Pandas and NumPy
- Data Visualisation
- Business Data Analysis
- KPI Analysis
- Interactive Dashboard Development
- Streamlit

## Conclusion

This project demonstrates an end-to-end retail data analysis workflow using Python, from raw dataset exploration and preprocessing to business insights and interactive dashboard development.

The analysis provides a better understanding of sales performance, customer segments, regional profitability, product performance, and discount patterns.