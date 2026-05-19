
import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt

# Load data
df = pd.read_csv("data/final_ecommerce_data.csv")

# Sidebar Filter
st.sidebar.header("Dashboard Filters")

selected_state = st.sidebar.selectbox(
    "Select State",
    ["All"] + sorted(df['customer_state'].dropna().unique().tolist())
)

if selected_state != "All":
    df = df[df['customer_state'] == selected_state]

# Dashboard Title
st.title("E-Commerce Analytics Dashboard")

# KPI Section
total_revenue = df['payment_value'].sum()
total_orders = df['order_id'].nunique()
avg_delivery = df['delivery_days'].mean()

col1, col2, col3 = st.columns(3)

col1.metric("Total Revenue", f"${total_revenue:,.0f}")
col2.metric("Total Orders", total_orders)
col3.metric("Avg Delivery Days", round(avg_delivery, 2))

# Convert datetime
df['order_purchase_timestamp'] = pd.to_datetime(
    df['order_purchase_timestamp']
)

# Month-Year Column
df['month_year'] = (
    df['order_purchase_timestamp']
    .dt.to_period('M')
)

# Monthly Sales Trend
monthly_sales = (
    df.groupby('month_year')['payment_value']
    .sum()
)

st.subheader("Monthly Sales Trend")

fig, ax = plt.subplots(figsize=(10,4))

monthly_sales.plot(ax=ax)

plt.xticks(rotation=45)

st.pyplot(fig)

# Revenue by Payment Method
payment_method = (
    df.groupby('payment_type')['payment_value']
    .sum()
    .sort_values(ascending=False)
)

st.subheader("Revenue by Payment Method")

fig, ax = plt.subplots(figsize=(8,4))

payment_method.plot(kind='bar', ax=ax)

plt.xticks(rotation=0)

st.pyplot(fig)

# Top 10 States by Revenue
state_revenue = (
    df.groupby('customer_state')['payment_value']
    .sum()
    .sort_values(ascending=False)
    .head(10)
)

st.subheader("Top 10 States by Revenue")

fig, ax = plt.subplots(figsize=(10,4))

state_revenue.plot(kind='bar', ax=ax)

plt.xticks(rotation=0)

st.pyplot(fig)

# Delivery Time Distribution
st.subheader("Delivery Time Distribution")

fig, ax = plt.subplots(figsize=(10,4))

df['delivery_days'].hist(bins=30, ax=ax)

st.pyplot(fig)

# Customer Segmentation
segment_counts = {
    "Loyal": 50200,
    "Potential": 24200,
    "VIP": 15400,
    "At Risk": 6500
}

st.subheader("Customer Segmentation")

fig, ax = plt.subplots(figsize=(8,4))

pd.Series(segment_counts).plot(kind='bar', ax=ax)

plt.xticks(rotation=0)

st.pyplot(fig)

# Top Sellers
seller_revenue = (
    df.groupby('seller_id')['payment_value']
    .sum()
    .sort_values(ascending=False)
    .head(10)
)

st.subheader("Top 10 Sellers")

fig, ax = plt.subplots(figsize=(10,4))

seller_revenue.plot(kind='bar', ax=ax)

plt.xticks(rotation=45)

st.pyplot(fig)