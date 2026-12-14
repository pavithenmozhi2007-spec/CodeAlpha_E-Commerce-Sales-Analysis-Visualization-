
import streamlit as st
import pandas as pd
import plotly.express as px

# Page settings
st.set_page_config(
    page_title="E-Commerce Sales Dashboard",
    page_icon="🛒",
    layout="wide"
)

# Title
st.title("🛒 E-Commerce Sales Analysis Dashboard")
st.write("Analyze sales, revenue, profit and product performance.")

# Read dataset
df = pd.read_csv("ecommerce_sales.csv")
df["Order_Date"] = pd.to_datetime(df["Order_Date"])

# Sidebar filters
st.sidebar.header("Dashboard Filters")

categories = ["All"] + sorted(df["Category"].unique().tolist())
regions = ["All"] + sorted(df["Region"].unique().tolist())

selected_category = st.sidebar.selectbox(
    "Select Category", categories
)

selected_region = st.sidebar.selectbox(
    "Select Region", regions
)

# Apply filters
filtered_df = df.copy()

if selected_category != "All":
    filtered_df = filtered_df[
        filtered_df["Category"] == selected_category
    ]

if selected_region != "All":
    filtered_df = filtered_df[
        filtered_df["Region"] == selected_region
    ]

# KPI metrics
st.subheader("📊 Sales Overview")

col1, col2, col3 = st.columns(3)

total_sales = filtered_df["Sales"].sum()
total_profit = filtered_df["Profit"].sum()
total_orders = filtered_df["Order_ID"].nunique()

col1.metric("Total Revenue", f"₹{total_sales:,.0f}")
col2.metric("Total Profit", f"₹{total_profit:,.0f}")
col3.metric("Total Orders", total_orders)

if filtered_df.empty:
    st.warning("No sales data available for these filters.")
else:
    # Monthly sales chart
    st.subheader("📈 Monthly Sales Analysis")

    monthly_sales = (
        filtered_df.groupby(
            filtered_df["Order_Date"].dt.to_period("M")
        )["Sales"].sum().reset_index()
    )

    monthly_sales["Month"] = (
        monthly_sales["Order_Date"].astype(str)
    )

    fig1 = px.line(
        monthly_sales,
        x="Month",
        y="Sales",
        markers=True,
        title="Monthly Revenue Trend"
    )

    st.plotly_chart(fig1, use_container_width=True)

    # Category sales chart
    st.subheader("📦 Category-wise Sales")

    category_sales = filtered_df.groupby(
        "Category"
    )["Sales"].sum().reset_index()

    fig2 = px.bar(
        category_sales,
        x="Category",
        y="Sales",
        color="Category",
        title="Sales by Product Category"
    )

    st.plotly_chart(fig2, use_container_width=True)

    # Region sales chart
    st.subheader("🌍 Region-wise Sales")

    region_sales = filtered_df.groupby(
        "Region"
    )["Sales"].sum().reset_index()

    fig3 = px.pie(
        region_sales,
        names="Region",
        values="Sales",
        title="Regional Sales Distribution"
    )

    st.plotly_chart(fig3, use_container_width=True)

    # Top selling products
    st.subheader("🏆 Top Selling Products")

    product_sales = filtered_df.groupby(
        "Product"
    )["Sales"].sum().reset_index()

    product_sales = product_sales.sort_values(
        by="Sales", ascending=False
    )

    fig4 = px.bar(
        product_sales,
        x="Sales",
        y="Product",
        orientation="h",
        title="Product Sales Ranking"
    )

    st.plotly_chart(fig4, use_container_width=True)

    # Dataset table
    st.subheader("📋 Sales Data")

    st.dataframe(filtered_df, use_container_width=True)

st.success("Dashboard loaded successfully!")
