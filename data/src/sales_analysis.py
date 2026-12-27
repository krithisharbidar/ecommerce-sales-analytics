import sqlite3
import pandas as pd

from pathlib import Path

# Database location
PROJECT_DIR = Path(__file__).resolve().parents[2]

DB_PATH = PROJECT_DIR / "ecommerce.db"


def analyse_sales():

    # Connect to database
    connection = sqlite3.connect(DB_PATH)

    # Fetch sales data
    sales = pd.read_sql_query(
        "SELECT * FROM sales",
        connection
    )

    connection.close()

    if sales.empty:
        print("No sales data available!")
        return

    # Convert date column
    sales["order_date"] = pd.to_datetime(
        sales["order_date"]
    )

    # 1. Total Revenue
    total_revenue = sales["revenue"].sum()

    print("\nTotal Revenue:", round(total_revenue, 2))

    # 2. Total Orders
    total_orders = sales["order_id"].nunique()

    print("\nTotal Orders:", total_orders)

    # 3. Average Order Value
    average_order = total_revenue / total_orders

    print("\nAverage Order Value:", round(average_order, 2))

    # 4. Best Selling Products
    print("\nTop 5 Best Selling Products:")

    top_products = sales.groupby(
        "product_name"
    )["quantity"].sum().sort_values(
        ascending=False
    ).head(5)

    print(top_products)

    # 5. Category-wise Revenue
    print("\nCategory-wise Revenue:")

    category_revenue = sales.groupby(
        "category"
    )["revenue"].sum().sort_values(
        ascending=False
    )

    print(category_revenue)

    # 6. Monthly Revenue
    sales["month"] = sales["order_date"].dt.to_period("M")

    monthly_revenue = sales.groupby(
        "month"
    )["revenue"].sum()

    print("\nMonthly Revenue:")

    print(monthly_revenue)

    # 7. Top Customers
    print("\nTop 5 Customers:")

    top_customers = sales.groupby(
        "customer_id"
    )["revenue"].sum().sort_values(
        ascending=False
    ).head(5)

    print(top_customers)


if __name__ == "__main__":

    analyse_sales()