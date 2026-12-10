# 🛒 Supermart Grocery Sales Dashboard

**Student:** Sneha Khadke\
**Project Name:** Supermart Grocery Sales Dashboard\
**Tools Used:** Python, Pandas, Streamlit, Plotly\

------------------------------------------------------------------------

## 1. Project Overview

The Supermart Grocery Sales Dashboard is an interactive data analytics
project developed using Python and Streamlit.

The objective of this project is to analyze grocery retail sales data
and present meaningful business insights through key performance
indicators (KPIs) and interactive visualizations. The dashboard helps
users understand sales performance, profitability, order trends, and
business patterns to support data-driven decision-making.

## 2. Dataset

The project uses the Supermart Grocery Sales dataset in CSV format.

-   **Original dataset:** Supermart Grocery Sales dataset
-   **Cleaned dataset:** `supermart_cleaned.csv`
-   **Format:** CSV
-   **Data preparation:** Python and Pandas

The dataset contains grocery retail sales information used for the
analysis presented in the dashboard.

## 3. Data Cleaning and Preparation

Data cleaning and preparation were performed using Python and Pandas.

The preparation process included:

-   Checking missing values.
-   Checking duplicate records.
-   Converting columns to appropriate data types.
-   Processing date-related columns.
-   Converting numerical columns to appropriate formats.
-   Creating additional columns required for analysis.
-   Saving the cleaned dataset for dashboard development.

## 4. Technologies Used

  Technology           Purpose
  -------------------- -------------------------------------
  Python               Programming and data processing
  Pandas               Data cleaning and manipulation
  Streamlit            Interactive dashboard development
  Plotly               Charts and visualizations
  Visual Studio Code   Development environment
  Git and GitHub       Version control and project sharing

## 5. Key Performance Indicators (KPIs)

The dashboard displays the following business performance metrics:

-   **Total Sales:** Overall sales revenue.
-   **Total Profit:** Overall profit generated.
-   **Total Orders:** Number of orders recorded.
-   **Profit Margin:** Profit as a percentage of sales.

## 5. Dashboard KPI Snapshot

The following figures are transcribed from the dashboard screenshot:

| KPI | Value |
|---|---:|
| Total Sales | ₹14,956,982 |
| Total Profit | ₹3,747,121 |
| Total Orders | 9,994 |
| Profit Margin | 25.05% |

## 6. Dashboard Features

The dashboard provides an at-a-glance view of grocery business
performance through:

-   Business Performance Overview
-   Overall Sales Performance Analysis
-   Category-wise Sales Analysis
-   Monthly Sales Trends
-   Interactive charts and visualizations
-   Business insights and performance monitoring

## 7. Key Business Insights

The KPI snapshot indicates that the dataset records total sales of
₹14,956,982 and total profit of ₹3,747,121 across 9,994 orders, with a
displayed profit margin of 25.05%.

The dashboard's category and time-based visualizations can be used to
explore which areas contribute to sales and how performance changes over
time. Specific category or monthly winners should be identified from the
corresponding charts before making business decisions.

## 8. Business Recommendations

The dashboard can support the following practical recommendations:

1.  **Monitor category performance:** Compare sales and profit by
    category regularly. Give additional attention to categories that
    contribute strongly to both revenue and profit.
2.  **Review low-profit categories:** Investigate categories with
    comparatively low profit or profit margins. Review product costs,
    discounts, pricing, and operating expenses before changing prices.
3.  **Plan around sales trends:** Use the monthly sales trend to
    identify stronger and weaker periods. Align inventory, staffing, and
    promotional campaigns with observed demand.
4.  **Protect profitable sales:** Track profit margin alongside total
    sales so that revenue growth is not achieved at the expense of
    profitability.
5.  **Improve inventory planning:** Use category-level sales patterns to
    prioritize replenishment of products with consistent demand and
    reduce the risk of excess stock.
6.  **Review performance regularly:** Refresh the dataset and monitor
    the KPIs over time to identify changes early and evaluate whether
    business actions are effective.

*These are general recommendations based on the types of analysis
available in the dashboard. Validate each action against the detailed
chart values and business context before implementation.*

## 9. Project Structure

``` text
Supermart_Grocery_Dashboard/
│
├── data/
│   ├── Supermart Grocery Sales Dataset
│   └── supermart_cleaned.csv
│
├── screenshots/
│   ├── dashboard.png
│   └── dashboard.pdf
│
├── app.py
├── cleaning.py
├── analysis.py
└── README.md
```

## 10. How to Run the Project

### Step 1: Clone the repository

``` bash
https://github.com/sneha-khadke/Supermart-Grocery-Sales-Dashboard
```

### Step 2: Open the project folder

``` bash
cd Supermart_Grocery_Dashboard
```

### Step 3: Install the required libraries

``` bash
pip install streamlit pandas plotly
```

If the project uses additional libraries, install those as well.

### Step 4: Run the Streamlit application

``` bash
streamlit run app.py
```

### Step 5: Open the dashboard

Open this address in your browser:

``` text
http://localhost:8501
```

## 11. Dashboard Preview

The dashboard screenshot and PDF report are saved in the `screenshots/`
folder.

### Dashboard Screenshot

![Supermart Grocery Sales Dashboard](screenshots/dashboard.png)

### PDF Report

[View Dashboard PDF](screenshots/dashboard.pdf)

## 12. Conclusion

The Supermart Grocery Sales Dashboard demonstrates practical skills in
Python programming, data cleaning, data analysis, and interactive
dashboard development.

It transforms grocery sales data into visual information that helps
users review business performance, explore sales trends, and identify
areas for further investigation. The recommendations provide a starting
point for using these insights to support business decisions.

------------------------------------------------------------------------

**Developed by Sneha Khadke**\