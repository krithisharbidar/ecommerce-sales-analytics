import streamlit as st
import pandas as pd
import sqlite3
import plotly.express as px

from pathlib import Path

# Database location
PROJECT_DIR = Path(__file__).resolve().parent

DB_PATH = PROJECT_DIR / "ecommerce.db"

# Page configuration
st.set_page_config(
    page_title="E-Commerce Analytics",
    page_icon="🛍️",
    layout="wide"
)

# Dashboard title
st.title("🛍️ E-Commerce Sales Dashboard")

st.write("Business Performance Analytics")

# Fetch sales data
@st.cache_data
def load_data():

    connection = sqlite3.connect(DB_PATH)

    sales = pd.read_sql_query(
        "SELECT * FROM sales",
        connection
    )

    connection.close()

    return sales


sales = load_data()

if sales.empty:

    st.warning("No sales data available.")

    st.stop()

sales["order_date"] = pd.to_datetime(
    sales["order_date"]
)

# Sidebar filters
st.sidebar.header("Filters")

categories = ["All"] + sorted(
    sales["category"].unique().tolist()
)

selected_category = st.sidebar.selectbox(
    "Select Category",
    categories
)

if selected_category != "All":

    sales = sales[
        sales["category"] == selected_category
    ]

# Calculate KPIs
total_revenue = sales["revenue"].sum()

total_orders = sales["order_id"].nunique()

total_quantity = sales["quantity"].sum()

average_order = (
    total_revenue / total_orders
    if total_orders else 0
)

# KPI cards
col1, col2, col3, col4 = st.columns(4)

col1.metric(
    "Total Revenue",
    f"${total_revenue:,.2f}"
)

col2.metric(
    "Total Orders",
    total_orders
)

col3.metric(
    "Units Sold",
    total_quantity
)

col4.metric(
    "Average Order Value",
    f"${average_order:,.2f}"
)

st.divider()

# Monthly revenue
st.subheader("📈 Monthly Revenue")

monthly_sales = sales.copy()

monthly_sales["Month"] = (
    monthly_sales["order_date"].dt.to_period("M").astype(str)
)

monthly_revenue = monthly_sales.groupby(
    "Month"
)["revenue"].sum().reset_index()

fig1 = px.line(
    monthly_revenue,
    x="Month",
    y="revenue",
    markers=True,
    title="Monthly Revenue Trend"
)

st.plotly_chart(
    fig1,
    use_container_width=True
)

# Category revenue
st.subheader("📊 Category-wise Revenue")

category_data = sales.groupby(
    "category"
)["revenue"].sum().reset_index()

fig2 = px.bar(
    category_data,
    x="category",
    y="revenue",
    title="Revenue by Category"
)

st.plotly_chart(
    fig2,
    use_container_width=True
)

# Best-selling products
st.subheader("🏆 Top 5 Products")

top_products = sales.groupby(
    "product_name"
)["quantity"].sum().reset_index()

top_products = top_products.sort_values(
    by="quantity",
    ascending=False
).head(5)

fig3 = px.bar(
    top_products,
    x="product_name",
    y="quantity",
    title="Top Selling Products"
)

st.plotly_chart(
    fig3,
    use_container_width=True
)

# Sales transactions
st.subheader("📋 Sales Transactions")

st.dataframe(
    sales,
    use_container_width=True
)

# Download report
csv = sales.to_csv(index=False).encode("utf-8")

st.download_button(
    label="Download Sales Report",
    data=csv,
    file_name="ecommerce_sales.csv",
    mime="text/csv"
)