import streamlit as st
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
from pathlib import Path

# ==========================================
# PAGE CONFIGURATION
# ==========================================

st.set_page_config(
    page_title="Supermart Grocery Analytics",
    page_icon="🛒",
    layout="wide",
    initial_sidebar_state="expanded"
)

# ==========================================
# CUSTOM CSS
# ==========================================

st.markdown("""
<style>

.stApp {
    background-color: #F7F8FC;
}

.block-container {
    padding-top: 3rem;
    padding-bottom: 2rem;
}

.main-title {
    font-size: 32px;
    font-weight: 800;
    color: #172554;
}

.sub-title {
    color: #64748B;
    font-size: 14px;
}

.section-title {
    color: #172554;
    font-size: 23px;
    font-weight: 750;
    margin-top: 20px;
}

.business-question {
    background: #EEF2FF;
    border-left: 5px solid #6366F1;
    padding: 18px;
    border-radius: 12px;
    color: #172554;
    margin-bottom: 20px;
}

.metric-card {
    background: white;
    border: 1px solid #E2E8F0;
    border-radius: 14px;
    padding: 20px;
    box-shadow: 0 2px 8px rgba(15,23,42,0.04);
}

.metric-label {
    color: #64748B;
    font-size: 14px;
}

.metric-value {
    color: #1E3A8A;
    font-size: 27px;
    font-weight: 800;
}

</style>
""", unsafe_allow_html=True)


# ==========================================
# LOAD CLEANED DATASET
# ==========================================

@st.cache_data
def load_data():

    file_path = Path("data/supermart_cleaned.csv")

    df = pd.read_csv(file_path)

# Convert Order Date into datetime format

    df["Order Date"] = pd.to_datetime(
        df["Order Date"],
        format="mixed",
        dayfirst=True,
        errors="coerce"
    )

    return df

df = load_data()

st.sidebar.write("Minimum Date:", df["Order Date"].min())
st.sidebar.write("Maximum Date:", df["Order Date"].max())
st.sidebar.write("Total Records:", len(df))
st.sidebar.write("Missing Dates:", df["Order Date"].isna().sum())

# ==========================================
# SIDEBAR FILTERS
# ==========================================

st.sidebar.title("🛒 Supermart Analytics")

st.sidebar.markdown("---")

st.sidebar.subheader("Dashboard Filters")

min_date = df["Order Date"].min().date()
max_date = df["Order Date"].max().date()

# Separate Start and End Date Pickers

start_date = st.sidebar.date_input(
    "Start Date",
    value=min_date,
    min_value=min_date,
    max_value=max_date,
    key="start_date"
)

end_date = st.sidebar.date_input(
    "End Date",
    value=max_date,
    min_value=min_date,
    max_value=max_date,
    key="end_date"
)

categories = st.sidebar.multiselect(
    "Select Categories",
    options=sorted(df["Category"].unique()),
    default=sorted(df["Category"].unique())
)

regions = st.sidebar.multiselect(
    "Select Regions",
    options=sorted(df["Region"].unique()),
    default=sorted(df["Region"].unique())
)

cities = st.sidebar.multiselect(
    "Select Cities",
    options=sorted(df["City"].unique()),
    default=sorted(df["City"].unique())
)


# ==========================================
# APPLY FILTERS
# ==========================================

if start_date > end_date:
    st.sidebar.error("Start date cannot be after end date.")
    st.stop()

filtered_df = df.copy()

filtered_df = filtered_df[
    (filtered_df["Order Date"].dt.date >= start_date) &
    (filtered_df["Order Date"].dt.date <= end_date)
]

filtered_df = filtered_df[
    (filtered_df["Category"].isin(categories)) &
    (filtered_df["Region"].isin(regions)) &
    (filtered_df["City"].isin(cities))
]
# ==========================================
# DASHBOARD HEADER
# ==========================================

st.markdown(
    '<div class="main-title">🛒 Supermart Grocery Sales Dashboard</div>',
    unsafe_allow_html=True
)

st.markdown(
    '<div class="sub-title">'
    'Retail Analytics | Sales • Profit • Products • Geography'
    '</div>',
    unsafe_allow_html=True
)

st.markdown("---")


if filtered_df.empty:

    st.warning("No records found. Please adjust your filters.")

    st.stop()


# ==========================================
# KPI CALCULATIONS
# ==========================================

total_sales = filtered_df["Sales"].sum()

total_profit = filtered_df["Profit"].sum()

total_orders = filtered_df["Order ID"].nunique()

average_order_value = (
    total_sales / total_orders if total_orders else 0
)

total_discount = filtered_df["Discount"].mean()

profit_margin = (
    (total_profit / total_sales) * 100
    if total_sales else 0
)


# ==========================================
# KPI CARDS
# ==========================================

st.markdown("### 📊 Business Performance Overview")

col1, col2, col3, col4 = st.columns(4)

kpis = [
    (col1, "Total Sales", f"₹{total_sales:,.0f}"),
    (col2, "Total Profit", f"₹{total_profit:,.0f}"),
    (col3, "Total Orders", f"{total_orders:,}"),
    (col4, "Profit Margin", f"{profit_margin:.2f}%")
]

for col, label, value in kpis:

    with col:

        st.markdown(
            f"""
            <div class="metric-card">
                <div class="metric-label">{label}</div>
                <div class="metric-value">{value}</div>
            </div>
            """,
            unsafe_allow_html=True
        )

st.markdown("---")


# ==========================================
# OBJECTIVE 1
# ==========================================

st.markdown(
    '<div class="section-title">'
    '01. Understand Overall Sales Performance'
    '</div>',
    unsafe_allow_html=True
)

st.markdown(
    '<div class="business-question">'
    '<b>Business Question:</b><br>'
    'How is the overall grocery business performing?'
    '</div>',
    unsafe_allow_html=True
)

col1, col2 = st.columns(2)

# Category contribution

with col1:

    category_sales = (
        filtered_df.groupby("Category")["Sales"]
        .sum()
        .reset_index()
        .sort_values("Sales", ascending=False)
    )

    fig = px.pie(
        category_sales,
        names="Category",
        values="Sales",
        hole=0.55,
        title="Category Contribution to Total Sales",
        color_discrete_sequence=px.colors.qualitative.Bold
    )

    st.plotly_chart(fig, width="stretch")


# Monthly sales trend

with col2:

    monthly_sales = (
        filtered_df.groupby("Year_Month")["Sales"]
        .sum()
        .reset_index()
        .sort_values("Year_Month")
    )

    fig = px.line(
        monthly_sales,
        x="Year_Month",
        y="Sales",
        markers=True,
        title="Monthly Sales Trend",
        color_discrete_sequence=["#4F46E5"]
    )

    st.plotly_chart(fig, width="stretch")


# Regional sales

region_sales = (
    filtered_df.groupby("Region")["Sales"]
    .sum()
    .reset_index()
    .sort_values("Sales", ascending=False)
)

fig = px.bar(
    region_sales,
    x="Region",
    y="Sales",
    title="Region-wise Sales Performance",
    color="Sales",
    color_continuous_scale="Blues"
)

st.plotly_chart(fig, width="stretch")


# ==========================================
# OBJECTIVE 2
# ==========================================

st.markdown("---")

st.markdown(
    '<div class="section-title">'
    '02. Understand Product Performance'
    '</div>',
    unsafe_allow_html=True
)

st.markdown(
    '<div class="business-question">'
    '<b>Business Question:</b><br>'
    'Which products and categories are driving sales and profit?'
    '</div>',
    unsafe_allow_html=True
)

col1, col2 = st.columns(2)

# Subcategory sales

with col1:

    subcategory_sales = (
        filtered_df.groupby("Sub Category")["Sales"]
        .sum()
        .reset_index()
        .sort_values("Sales", ascending=False)
    )

    fig = px.bar(
        subcategory_sales,
        x="Sales",
        y="Sub Category",
        orientation="h",
        title="Subcategory-wise Sales",
        color="Sales",
        color_continuous_scale="Blues"
    )

    fig.update_layout(yaxis={"categoryorder": "total ascending"})

    st.plotly_chart(fig, width="stretch")


# Category sales and profit

with col2:

    category_performance = (
        filtered_df.groupby("Category")[["Sales", "Profit"]]
        .sum()
        .reset_index()
    )

    fig = px.bar(
        category_performance,
        x="Category",
        y=["Sales", "Profit"],
        barmode="group",
        title="Category-wise Sales and Profit",
        color_discrete_sequence=["#4F46E5", "#06B6D4"]
    )

    st.plotly_chart(fig, width="stretch")


# High sales but low profit

subcategory_performance = (
    filtered_df.groupby("Sub Category")[["Sales", "Profit"]]
    .sum()
    .reset_index()
)

fig = px.scatter(
    subcategory_performance,
    x="Sales",
    y="Profit",
    size="Sales",
    color="Sub Category",
    title="High Sales vs Profit by Subcategory",
    hover_name="Sub Category"
)

st.plotly_chart(fig, width="stretch")


# ==========================================
# OBJECTIVE 3
# ==========================================

st.markdown("---")

st.markdown(
    '<div class="section-title">'
    '03. Understand Profit and Discount'
    '</div>',
    unsafe_allow_html=True
)

st.markdown(
    '<div class="business-question">'
    '<b>Business Question:</b><br>'
    'How are discounts and profit related to business performance?'
    '</div>',
    unsafe_allow_html=True
)

col1, col2 = st.columns(2)

# Category profit

with col1:

    category_profit = (
        filtered_df.groupby("Category")["Profit"]
        .sum()
        .reset_index()
        .sort_values("Profit", ascending=False)
    )

    fig = px.bar(
        category_profit,
        x="Category",
        y="Profit",
        title="Category-wise Profit",
        color="Profit",
        color_continuous_scale="Purples"
    )

    st.plotly_chart(fig, width="stretch")


# Discount vs profit

with col2:

    fig = px.scatter(
        filtered_df,
        x="Discount",
        y="Profit",
        color="Category",
        hover_data=["Sales", "Sub Category"],
        title="Relationship Between Discount and Profit"
    )

    st.plotly_chart(fig, width="stretch")


# Region profit

region_profit = (
    filtered_df.groupby("Region")["Profit"]
    .sum()
    .reset_index()
    .sort_values("Profit", ascending=False)
)

fig = px.bar(
    region_profit,
    x="Region",
    y="Profit",
    title="Region-wise Profit Performance",
    color="Profit",
    color_continuous_scale="Purples"
)

st.plotly_chart(fig, width="stretch")


# ==========================================
# OBJECTIVE 4
# ==========================================

st.markdown("---")

st.markdown(
    '<div class="section-title">'
    '04. Understand Geographic Performance'
    '</div>',
    unsafe_allow_html=True
)

st.markdown(
    '<div class="business-question">'
    '<b>Business Question:</b><br>'
    'Which locations are contributing most to the business?'
    '</div>',
    unsafe_allow_html=True
)

col1, col2 = st.columns(2)

# State sales

with col1:

    state_sales = (
        filtered_df.groupby("State")["Sales"]
        .sum()
        .reset_index()
    )

    fig = px.bar(
        state_sales,
        x="State",
        y="Sales",
        title="State-wise Sales Performance",
        color="Sales",
        color_continuous_scale="Blues"
    )

    st.plotly_chart(fig, width="stretch")


# City sales

with col2:

    city_sales = (
        filtered_df.groupby("City")["Sales"]
        .sum()
        .reset_index()
        .sort_values("Sales", ascending=False)
    )

    fig = px.bar(
        city_sales.head(10),
        x="Sales",
        y="City",
        orientation="h",
        title="Top 10 Cities by Sales",
        color="Sales",
        color_continuous_scale="Purples"
    )

    fig.update_layout(yaxis={"categoryorder": "total ascending"})

    st.plotly_chart(fig, width="stretch")
    

# City sales and profit comparison

city_performance = (
    filtered_df.groupby("City")[["Sales", "Profit"]]
    .sum()
    .reset_index()
)

fig = px.scatter(
    city_performance,
    x="Sales",
    y="Profit",
    size="Sales",
    color="City",
    hover_name="City",
    title="City-wise Sales vs Profit"
)

st.plotly_chart(fig, width="stretch")


# ==========================================
# DATA TABLE
# ==========================================

st.markdown("---")

st.markdown("### 📋 Sales Data Explorer")

st.dataframe(
    filtered_df,
    column_config={
        "Order Date": st.column_config.DateColumn(
            "Order Date",
            format="MM-DD-YYYY"
        )
    },
    width="stretch"
)


# ==========================================
# DOWNLOAD REPORT
# ==========================================

csv_data = filtered_df.to_csv(index=False).encode("utf-8")

st.download_button(
    label="⬇️ Download Filtered Sales Data",
    data=csv_data,
    file_name="supermart_sales_report.csv",
    mime="text/csv"
)


# ==========================================
# FOOTER
# ==========================================

st.markdown("---")

st.markdown(
    """
    <div style="text-align:center; color:#64748B;">
        Supermart Grocery Sales Dashboard |
        Built with Python, Pandas, Streamlit and Plotly
    </div>
    """,
    unsafe_allow_html=True
)