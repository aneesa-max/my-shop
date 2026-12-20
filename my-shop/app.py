
# ============================================================
# SHOP SALES PROJECT
# FILE: app.py
# STEPS 22 TO 25
# ============================================================


# STEP 22: IMPORT LIBRARIES AND START DASHBOARD

import pandas as pd
import streamlit as st

# Set dashboard page configuration
st.set_page_config(
    page_title="Shop Sales Dashboard",
    page_icon="🛒",
    layout="wide"
)

# Read cleaned sales data
data = pd.read_csv("data/clean/orders_clean.csv")

# Convert order date into datetime
data["order_date"] = pd.to_datetime(data["order_date"])

# Extract month from date
data["month"] = data["order_date"].dt.strftime("%Y-%m")

# Display dashboard title
st.title("🛒 Shop Sales Dashboard")

st.write("Analyze shop sales, customer ratings and delivery performance.")


# ============================================================
# STEP 23: ADD CITY AND CATEGORY FILTERS
# ============================================================

# Get available cities
cities = sorted(data["city"].dropna().unique())

# Create city filter
chosen_cities = st.sidebar.multiselect(
    "Select City",
    cities,
    default=cities
)

# Get available categories
categories = sorted(data["category"].dropna().unique())

# Create category filter
chosen_categories = st.sidebar.multiselect(
    "Select Category",
    categories,
    default=categories
)

# Filter data based on selected city and category
view = data[
    data["city"].isin(chosen_cities) &
    data["category"].isin(chosen_categories)
].copy()

st.sidebar.write("Selected Orders:", len(view))


# ============================================================
# STEP 24: DISPLAY MAIN SALES METRICS
# ============================================================

# Create three dashboard columns
a, b, c = st.columns(3)

# Calculate total sales
total_sales = view["total"].sum()

# Calculate total orders
total_orders = len(view)

# Calculate average rating
average_rating = view["rating"].mean()

# Display total sales
a.metric(
    "💰 Total Sales (Rs)",
    f"{total_sales:,.0f}"
)

# Display total orders
b.metric(
    "📦 Total Orders",
    total_orders
)

# Display average customer rating
c.metric(
    "⭐ Average Rating",
    f"{average_rating:.2f}" if pd.notna(average_rating) else "N/A"
)


# ============================================================
# STEP 25: ADD CHARTS AND ORDERS TABLE
# ============================================================


# ------------------------------------------------------------
# CHART 1: SALES BY CATEGORY
# ------------------------------------------------------------

st.subheader("📊 Sales By Category")

# Group sales by category
category_sales = view.groupby("category")["total"].sum()

# Display bar chart
st.bar_chart(category_sales)


# ------------------------------------------------------------
# CHART 2: SALES PER MONTH
# ------------------------------------------------------------

st.subheader("📈 Sales Per Month")

# Group sales by month
monthly_sales = view.groupby("month")["total"].sum()

# Display line chart
st.line_chart(monthly_sales)


# ------------------------------------------------------------
# CHART 3: DELIVERY DAYS AND CUSTOMER RATING
# ------------------------------------------------------------

st.subheader("📉 Delivery Days and Customer Rating")

# Display scatter chart
st.scatter_chart(
    view,
    x="delivery_days",
    y="rating"
)


# ------------------------------------------------------------
# TABLE: DISPLAY ALL FILTERED ORDERS
# ------------------------------------------------------------

st.subheader("📋 Complete Orders Table")

# Display filtered orders
st.dataframe(
    view,
    use_container_width=True
)


# ============================================================
# DASHBOARD FOOTER
# ============================================================

st.divider()

st.caption("Shop Sales Analysis Project | Python, Pandas and Streamlit")
