
# ============================================================
# SHOP SALES PROJECT
# FILE: pipeline.py
# STEPS 4 TO 21
# ============================================================


# STEP 4: IMPORT LIBRARIES AND LOAD DATA

import os
import sqlite3
import pandas as pd
import matplotlib.pyplot as plt

# Create folders if they do not exist
os.makedirs("data/clean", exist_ok=True)
os.makedirs("charts", exist_ok=True)

# Read CSV files
customers = pd.read_csv("data/raw/customers.csv")
orders = pd.read_csv("data/raw/orders.csv")

print("Customers:", len(customers))
print("Orders:", len(orders))


# ============================================================
# STEP 5: INSPECT THE DATA
# ============================================================

# Display first 3 rows
print("\nFirst 3 Orders:")
print(orders[["order_id", "category", "qty", "price", "rating"]].head(3))

# Check missing values
print("\nMissing Values:")
print(orders.isna().sum())

# Check duplicate rows
print("\nDuplicate Rows:", orders.duplicated().sum())


# ============================================================
# STEP 6: REMOVE DUPLICATE ORDERS
# ============================================================

# Store original number of orders
raw_count = len(orders)

# Remove duplicate rows
orders = orders.drop_duplicates()

# Calculate removed duplicates
copies = raw_count - len(orders)

print("\nAfter Removing Duplicates:", len(orders))


# ============================================================
# STEP 7: CLEAN CATEGORY NAMES
# ============================================================

# Remove extra spaces and capitalize category names
orders["category"] = (
    orders["category"]
    .astype("string")
    .str.strip()
    .str.title()
)

# Correct incorrect category names
orders["category"] = orders["category"].replace({
    "Electronic": "Electronics",
    "Clothes": "Clothing"
})

print("\nCategories:")
print(orders["category"].unique())


# ============================================================
# STEP 8: CONVERT PRICE INTO NUMERIC FORMAT
# ============================================================

# Convert price column into string format first
orders["price"] = orders["price"].astype("string")

# Remove Rs, commas and extra spaces
orders["price"] = (
    orders["price"]
    .str.replace("Rs", "", regex=False)
    .str.replace(",", "", regex=False)
    .str.strip()
)

# Convert price text into numeric values
# Invalid values will become NaN
orders["price"] = pd.to_numeric(
    orders["price"],
    errors="coerce"
)

print("\nConverted Prices:")
print(orders["price"].head(5))

print("Price Data Type:", orders["price"].dtype)


# ============================================================
# STEP 9: CONVERT ORDER DATE INTO DATETIME
# ============================================================

# Convert date text into actual datetime format
# Invalid dates will become NaT
orders["order_date"] = pd.to_datetime(
    orders["order_date"],
    format="%Y-%m-%d",
    errors="coerce"
)

# Count invalid dates
print("\nWrong Dates:", orders["order_date"].isna().sum())


# ============================================================
# STEP 10: SEPARATE INVALID ORDERS
# ============================================================

# Create a reason column
orders["reason"] = ""

# Check missing quantity
orders.loc[
    orders["qty"].isna(),
    "reason"
] = "qty is missing"

# Check quantity below 1
orders.loc[
    orders["qty"] < 1,
    "reason"
] = "qty is below 1"

# Check price greater than 100000
orders.loc[
    orders["price"] > 100000,
    "reason"
] = "price is too high"

# Check invalid dates
orders.loc[
    orders["order_date"].isna(),
    "reason"
] = "date does not exist"

# Separate rejected orders
rejected = orders[orders["reason"] != ""].copy()

# Keep only clean orders
orders = orders[
    orders["reason"] == ""
].drop(columns="reason").copy()

print("\nRejected Orders:")
print(rejected[["order_id", "reason"]])

print("\nClean Orders:", len(orders))


# ============================================================
# STEP 11: VERIFY ORDER COUNTS
# ============================================================

# Check whether all orders are accounted for
print(
    raw_count, "-", copies, "-",
    len(rejected), "=", len(orders)
)

# Verify the calculation
assert raw_count - copies - len(rejected) == len(orders)

print("Order count verified successfully!")


# ============================================================
# STEP 12: CLEAN CUSTOMER DATA
# ============================================================

# Remove duplicate customers
customers = customers.drop_duplicates().copy()

# Clean city names and replace missing cities
customers["city"] = (
    customers["city"]
    .astype("string")
    .str.strip()
    .str.title()
    .fillna("Unknown")
)

print("\nClean Customers:", len(customers))

print("\nCustomer Cities:")
print(customers["city"].unique())


# ============================================================
# STEP 13: CALCULATE TOTAL SALES
# ============================================================

# Calculate total for each order
# Total = Quantity * Price
orders["total"] = orders["qty"] * orders["price"]

# Calculate total sales
print("\nTotal Sales:", orders["total"].sum())


# ============================================================
# STEP 14: SAVE DATA INTO SQLITE DATABASE
# ============================================================

# Connect to SQLite database
con = sqlite3.connect("data/shop.db")

# Save customer table
customers.to_sql(
    "customers",
    con,
    if_exists="replace",
    index=False
)

# Save orders table
orders.to_sql(
    "orders",
    con,
    if_exists="replace",
    index=False
)

print("\nData Saved in shop.db")


# ============================================================
# STEP 15: JOIN CUSTOMER AND ORDER TABLES USING SQL
# ============================================================

# SQL query to join both tables
query = """
SELECT
    orders.*,
    COALESCE(customers.city, 'Unknown') AS city
FROM orders
LEFT JOIN customers
ON orders.customer_id = customers.customer_id
"""

# Execute SQL query
data = pd.read_sql_query(query, con)

# Close database connection
con.close()

print("\nRows After SQL Join:", len(data))


# ============================================================
# STEP 16: SAVE CLEAN DATA INTO CSV FILES
# ============================================================

# Save clean orders
data.to_csv(
    "data/clean/orders_clean.csv",
    index=False
)

# Save rejected orders
rejected.to_csv(
    "data/clean/rejected_orders.csv",
    index=False
)

print("\nClean Files Saved Successfully!")


# ============================================================
# STEP 17: SALES BY CATEGORY
# ============================================================

# Group sales by category
# Calculate total sales for each category
# Sort from highest to lowest
by_category = (
    data.groupby("category")["total"]
    .sum()
    .sort_values(ascending=False)
)

print("\nSales By Category:")
print(by_category)

# Create bar chart
plt.figure()
plt.bar(by_category.index, by_category.values)

# Add title and labels
plt.title("Electronics Earns the Most")
plt.xlabel("Category")
plt.ylabel("Sales (Rs)")

# Adjust layout
plt.tight_layout()

# Save chart
plt.savefig("charts/1_category.png")
plt.close()


# ============================================================
# STEP 18: SALES PER MONTH
# ============================================================

# Convert order date into datetime
data["order_date"] = pd.to_datetime(data["order_date"])

# Extract year and month
data["month"] = data["order_date"].dt.strftime("%Y-%m")

# Group sales by month
by_month = data.groupby("month")["total"].sum()

print("\nSales Per Month:")
print(by_month)

# Create line chart
plt.figure()

plt.plot(
    by_month.index,
    by_month.values,
    marker="o"
)

# Set Y-axis minimum to zero
plt.ylim(bottom=0)

# Add title and labels
plt.title("Sales Per Month")
plt.xlabel("Month")
plt.ylabel("Sales (Rs)")

# Adjust layout
plt.tight_layout()

# Save chart
plt.savefig("charts/2_month.png")
plt.close()


# ============================================================
# STEP 19: DELIVERY AND CUSTOMER RATING
# ============================================================

# Calculate average rating for fast deliveries
# Fast delivery means 2 days or less
fast = data.loc[
    data["delivery_days"] <= 2,
    "rating"
].mean()

# Calculate average rating for slow deliveries
# Slow delivery means 5 days or more
slow = data.loc[
    data["delivery_days"] >= 5,
    "rating"
].mean()

print("\nDelivery and Rating:")
print("Fast:", round(fast, 2))
print("Slow:", round(slow, 2))

# Create scatter chart
plt.figure()

plt.scatter(
    data["delivery_days"],
    data["rating"]
)

# Add title and labels
plt.title("Slower Delivery Goes With Lower Ratings")
plt.xlabel("Delivery Days")
plt.ylabel("Rating")

# Adjust layout
plt.tight_layout()

# Save chart
plt.savefig("charts/3_rating.png")
plt.close()


# ============================================================
# STEP 20: DELIVERY TIME BY CITY
# ============================================================

# Group orders by city
# Calculate median delivery days
# Sort cities from fastest to slowest
delivery_by_city = (
    data.groupby("city")["delivery_days"]
    .median()
    .sort_values()
)

print("\nDelivery Time By City:")
print(delivery_by_city)


# ============================================================
# STEP 21: GENERATE DATA QUALITY REPORT
# ============================================================

# Open a text file in write mode
with open("quality_report.txt", "w", encoding="utf-8") as report:

    # Write original order count
    report.write(f"Raw orders: {raw_count}\n")

    # Write duplicate count
    report.write(f"Copies removed: {copies}\n")

    # Write rejected orders count
    report.write(f"Rejected: {len(rejected)}\n")

    # Write clean orders count
    report.write(f"Clean orders: {len(orders)}\n\n")

    # Write rejected order IDs and reasons
    report.write(
        rejected[["order_id", "reason"]]
        .to_string(index=False)
    )

print("\nQuality Report Saved Successfully!")

print("\n================================")
print("PIPELINE EXECUTED SUCCESSFULLY")
print("================================")
