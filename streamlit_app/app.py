"""
Retail / Customer Analytics Dashboard - Streamlit App
Run with: streamlit run app.py
"""

import streamlit as st
import pandas as pd
import plotly.express as px

st.set_page_config(page_title="Retail Customer Analytics", page_icon="🛍️", layout="wide")

@st.cache_data
def load_data():
    txn = pd.read_csv("data/transactions.csv", parse_dates=["Transaction_Date"])
    cust = pd.read_csv("data/customers.csv", parse_dates=["Join_Date"])

    order_counts = txn.groupby("Customer_ID")["Transaction_ID"].count().reset_index()
    order_counts.columns = ["Customer_ID", "Order_Count"]

    def segment(n):
        if n >= 16: return "VIP"
        elif n >= 6: return "Frequent"
        elif n >= 2: return "Occasional"
        else: return "One-Time"

    order_counts["Segment"] = order_counts["Order_Count"].apply(segment)
    txn = txn.merge(order_counts[["Customer_ID", "Segment"]], on="Customer_ID")
    txn = txn.merge(cust[["Customer_ID", "City", "Age_Group", "Gender", "Loyalty_Member"]], on="Customer_ID")
    return txn, cust, order_counts

txn, cust, order_counts = load_data()

# ─── SIDEBAR FILTERS ───────────────────────────────────────
st.sidebar.title("🔍 Filters")

categories = st.sidebar.multiselect("Category", options=txn["Category"].unique(), default=txn["Category"].unique())
channels = st.sidebar.multiselect("Channel", options=txn["Channel"].unique(), default=txn["Channel"].unique())
segments = st.sidebar.multiselect("Customer Segment", options=txn["Segment"].unique(), default=txn["Segment"].unique())
cities = st.sidebar.multiselect("City", options=txn["City"].unique(), default=txn["City"].unique())

date_min, date_max = txn["Transaction_Date"].min(), txn["Transaction_Date"].max()
date_range = st.sidebar.date_input("Transaction Date Range", value=(date_min, date_max), min_value=date_min, max_value=date_max)

filtered = txn[
    (txn["Category"].isin(categories)) &
    (txn["Channel"].isin(channels)) &
    (txn["Segment"].isin(segments)) &
    (txn["City"].isin(cities)) &
    (txn["Transaction_Date"] >= pd.to_datetime(date_range[0])) &
    (txn["Transaction_Date"] <= pd.to_datetime(date_range[1]))
]

# ─── HEADER ────────────────────────────────────────────────
st.title("🛍️ Retail / Customer Analytics Dashboard")
st.markdown("Interactive dashboard for customer behavior, segmentation & revenue trends")

# ─── KPI CARDS ─────────────────────────────────────────────
total_revenue = filtered["Total_Amount"].sum()
total_txns = filtered["Transaction_ID"].nunique()
unique_customers = filtered["Customer_ID"].nunique()
aov = filtered["Total_Amount"].mean() if total_txns else 0

all_orders = filtered.groupby("Customer_ID")["Transaction_ID"].count()
repeat_rate = (all_orders > 1).mean() * 100 if len(all_orders) else 0

col1, col2, col3, col4, col5 = st.columns(5)
col1.metric("Total Revenue", f"₹{total_revenue:,.0f}")
col2.metric("Total Transactions", f"{total_txns:,}")
col3.metric("Unique Customers", f"{unique_customers:,}")
col4.metric("Avg Order Value", f"₹{aov:,.0f}")
col5.metric("Repeat Customer Rate", f"{repeat_rate:.1f}%")

st.divider()

# ─── ROW 1: MONTHLY TREND + REPEAT vs ONE-TIME ─────────────
c1, c2 = st.columns(2)

with c1:
    monthly = filtered.groupby(filtered["Transaction_Date"].dt.to_period("M"))["Total_Amount"].sum().reset_index()
    monthly["Transaction_Date"] = monthly["Transaction_Date"].astype(str)
    fig = px.line(monthly, x="Transaction_Date", y="Total_Amount", title="Monthly Revenue Growth", markers=True)
    st.plotly_chart(fig, use_container_width=True)

with c2:
    type_counts = all_orders.apply(lambda x: "Repeat Customer" if x > 1 else "One-Time Customer").value_counts().reset_index()
    type_counts.columns = ["Type", "Count"]
    fig = px.pie(type_counts, names="Type", values="Count", title="Repeat vs One-Time Customers", hole=0.4,
                  color="Type", color_discrete_map={"Repeat Customer": "#3B8686", "One-Time Customer": "#C73E1D"})
    st.plotly_chart(fig, use_container_width=True)

# ─── ROW 2: CATEGORY + CHANNEL ─────────────────────────────
c3, c4 = st.columns(2)

with c3:
    cat_rev = filtered.groupby("Category")["Total_Amount"].sum().sort_values(ascending=False).reset_index()
    fig = px.bar(cat_rev, x="Category", y="Total_Amount", title="Revenue by Category", color="Total_Amount",
                  color_continuous_scale="Oranges")
    st.plotly_chart(fig, use_container_width=True)

with c4:
    chan_rev = filtered.groupby("Channel")["Total_Amount"].sum().reset_index()
    fig = px.bar(chan_rev, x="Channel", y="Total_Amount", title="Revenue by Channel", color="Channel")
    st.plotly_chart(fig, use_container_width=True)

# ─── ROW 3: CUSTOMER SEGMENTS + CITY ───────────────────────
c5, c6 = st.columns(2)

with c5:
    seg_rev = filtered.groupby("Segment")["Total_Amount"].sum().sort_values(ascending=False).reset_index()
    fig = px.bar(seg_rev, x="Segment", y="Total_Amount", title="Revenue by Customer Segment", color="Segment")
    st.plotly_chart(fig, use_container_width=True)

with c6:
    city_rev = filtered.groupby("City")["Total_Amount"].sum().sort_values(ascending=False).reset_index()
    fig = px.bar(city_rev, x="Total_Amount", y="City", orientation="h", title="Revenue by City")
    fig.update_layout(yaxis={'categoryorder': 'total ascending'})
    st.plotly_chart(fig, use_container_width=True)

# ─── ROW 4: LOYALTY + TOP CUSTOMERS ────────────────────────
c7, c8 = st.columns(2)

with c7:
    loyalty_rev = filtered.groupby("Loyalty_Member")["Total_Amount"].sum().reset_index()
    fig = px.pie(loyalty_rev, names="Loyalty_Member", values="Total_Amount", title="Loyalty Member vs Non-Member Revenue", hole=0.4)
    st.plotly_chart(fig, use_container_width=True)

with c8:
    top_cust = filtered.groupby("Customer_ID")["Total_Amount"].sum().sort_values(ascending=False).head(10).reset_index()
    top_cust = top_cust.merge(cust[["Customer_ID","City","Loyalty_Member"]], on="Customer_ID", how="left")
    top_cust.columns = ["Customer_ID","Lifetime_Value","City","Loyalty_Member"]
    st.subheader("Top 10 Customers by Lifetime Value")
    st.dataframe(top_cust, use_container_width=True, hide_index=True)

# ─── RAW DATA ──────────────────────────────────────────────
with st.expander("📋 View Filtered Raw Data"):
    st.dataframe(filtered, use_container_width=True)

st.divider()
st.caption("Built by Mohammad Sheran Asgar | Retail / Customer Analytics Project")
