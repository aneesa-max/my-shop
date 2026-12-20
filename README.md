
# 🛒 Shop Sales Analysis Project

## 📌 Project Overview

The Shop Sales Analysis Project is a Python-based data analysis and visualization project. It analyzes shop sales, customer information, product categories, delivery performance, and customer ratings.

This project uses Python, Pandas, Matplotlib, SQLite3, and Streamlit to clean raw data, perform analysis, generate charts, and build an interactive sales dashboard.

## 🎯 Project Objectives

- Load customer and order datasets from CSV files.
- Inspect and understand raw data.
- Identify and remove duplicate records.
- Handle missing and incorrect values.
- Clean product category names.
- Convert prices into numeric format.
- Convert order dates into datetime format.
- Separate invalid records from clean records.
- Calculate total sales for each order.
- Store cleaned data in an SQLite database.
- Join customer and order tables using SQL.
- Analyze sales by category and month.
- Analyze delivery performance and customer ratings.
- Generate visualizations using Matplotlib.
- Create an interactive dashboard using Streamlit.

## 🛠️ Technologies Used

| Technology | Purpose |
|------------|---------|
| Python | Programming Language |
| Pandas | Data Cleaning and Analysis |
| Matplotlib | Data Visualization |
| SQLite3 | Database Management |
| Streamlit | Interactive Dashboard |
| VS Code | Development Environment |

## 📁 Project Structure

```text
my-shop/
│
├── data/
│   ├── raw/
│   │   ├── customers.csv
│   │   └── orders.csv
│   │
│   ├── clean/
│   │   ├── orders_clean.csv
│   │   └── rejected_orders.csv
│   │
│   └── shop.db
│
├── charts/
│   ├── 1_category.png
│   ├── 2_month.png
│   └── 3_rating.png
│
├── pipeline.py
├── app.py
├── quality_report.txt
└── README.md
```

## 🧹 Data Cleaning Process

The following data cleaning operations are performed:

1. **Data Inspection:** Checks the first records, missing values, and duplicate rows.
2. **Duplicate Removal:** Removes repeated order records.
3. **Category Cleaning:** Removes extra spaces and corrects category names.
4. **Price Conversion:** Removes currency symbols and commas and converts prices into numeric values.
5. **Date Conversion:** Converts order dates into datetime format and identifies invalid dates.
6. **Invalid Record Separation:** Separates orders containing missing quantities, invalid quantities, excessive prices, or invalid dates.
7. **Customer Cleaning:** Removes duplicate customers and handles missing city names.
8. **Total Calculation:** Calculates order totals using quantity × price.

## 🗄️ Database and SQL Operations

SQLite3 is used to store cleaned customer and order information.

Two tables are created:

- `customers` - Stores customer information.
- `orders` - Stores cleaned order information.

An SQL LEFT JOIN combines both tables using `customer_id` and adds customer city information to each order.

## 📊 Data Analysis and Visualization

### 1. Sales by Category

- Groups orders by product category.
- Calculates total sales for each category.
- Displays results using a bar chart.

### 2. Sales per Month

- Extracts the month from order dates.
- Calculates monthly sales.
- Displays sales trends using a line chart.

### 3. Delivery and Customer Rating

- Compares fast delivery (2 days or less) with slow delivery (5 days or more).
- Calculates average customer ratings.
- Displays the relationship using a scatter plot.

### 4. Delivery by City

- Groups orders by city.
- Calculates median delivery days.
- Identifies the fastest and slowest delivery cities.

### 5. Quality Report

- Records original order count.
- Records duplicate orders removed.
- Records rejected orders.
- Records remaining clean orders.

## 🚀 Installation and Setup

### Step 1: Install Python

Install Python on your computer and configure it with VS Code.

### Step 2: Clone the Repository

```bash
git clone https://github.com/aneesa-max/my-shop.git
```

### Step 3: Open the Project Folder

```bash
cd my-shop
```

### Step 4: Install Required Libraries

```bash
python -m pip install pandas matplotlib streamlit
```

**Note:** SQLite3 is included with Python and does not require separate installation.

### Step 5: Prepare the Dataset

Place the following CSV files inside the `data/raw/` folder:

- `customers.csv`
- `orders.csv`

### Step 6: Run the Data Pipeline

```bash
python pipeline.py
```

This script cleans the datasets, performs analysis, saves the database, generates charts, and creates a quality report.

### Step 7: Run the Streamlit Dashboard

```bash
python -m streamlit run app.py
```

The interactive dashboard will open in your web browser.

## 📈 Dashboard Features

The Streamlit dashboard includes:

- Total Sales
- Total Orders
- Average Customer Rating
- City Filter
- Category Filter
- Sales by Category Bar Chart
- Monthly Sales Line Chart
- Delivery and Rating Scatter Chart
- Complete Orders Data Table

All dashboard metrics and charts update according to the selected filters.

## 🔍 Key Project Findings

Based on the project dataset:

| Finding | Result |
|---------|--------|
| Original Orders | 49 |
| Duplicate Orders Removed | 1 |
| Rejected Orders | 4 |
| Clean Orders | 44 |
| Total Sales | Rs 310,950 |
| Highest Sales Category | Electronics |
| Electronics Sales | Rs 226,100 |
| Highest Sales Month | June |
| June Sales | Rs 79,600 |
| Fast Delivery Average Rating | 4.54 |
| Slow Delivery Average Rating | 2.99 |
| Fastest Delivery City | Lahore |
| Slowest Delivery City | Islamabad |

## ⚠️ Project Limitations

- The project uses a limited sample dataset.
- Analysis depends on the accuracy of the original CSV files.
- Invalid records are separated instead of automatically corrected.
- The dashboard does not provide real-time sales updates.
- Results may not represent every shop or business.
- The relationship between delivery time and ratings does not prove causation.

## 📝 Conclusion

The Shop Sales Analysis Project demonstrates a complete data analysis workflow using Python.

It combines data cleaning, data manipulation, SQL database operations, data visualization, and interactive dashboard development.

The project converts raw shop sales data into meaningful business insights and demonstrates practical applications of Python in data analytics and business reporting.

## 👨‍💻 Tools and Technologies

- Python
- Pandas
- Matplotlib
- SQLite3
- Streamlit
- Visual Studio Code
- Git and GitHub

---

**Project:** Shop Sales Analysis Project

**Project Type:** Data Analysis and Visualization

**Language:** Python
