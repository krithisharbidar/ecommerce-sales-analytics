import pandas as pd
import random
import sqlite3

from datetime import datetime, timedelta
from pathlib import Path

from api import fetch_products
from cleaning import clean_products


# Database location
PROJECT_DIR = Path(__file__).resolve().parents[2]

DB_PATH = PROJECT_DIR / "ecommerce.db"


def generate_sales(products):

    random.seed(42)

    orders = []

    # Generate 200 sample orders
    for i in range(200):

        # Select random product
        product = products.sample(1).iloc[0]

        # Random quantity
        quantity = random.randint(1, 5)

        # Random customer
        customer_id = random.randint(1001, 1050)

        # Random order date
        order_date = datetime.now() - timedelta(
            days=random.randint(0, 180)
        )

        # Calculate revenue
        revenue = product["price"] * quantity

        orders.append({

            "order_id": i + 1,

            "product_id": product["product_id"],

            "product_name": product["product_name"],

            "category": product["category"],

            "price": product["price"],

            "quantity": quantity,

            "revenue": round(revenue, 2),

            "order_date": order_date.date(),

            "customer_id": customer_id

        })

    return pd.DataFrame(orders)


def save_sales(sales):

    connection = sqlite3.connect(DB_PATH)

    sales.to_sql(
        "sales",
        connection,
        if_exists="replace",
        index=False
    )

    connection.close()

    print("Sales data saved successfully!")


if __name__ == "__main__":

    # Fetch products from API
    products = fetch_products()

    # Clean products
    cleaned_products = clean_products(products)

    # Generate sales
    sales_data = generate_sales(cleaned_products)

    # Save into database
    save_sales(sales_data)

    print("\nSample Sales Data:")

    print(sales_data.head())

    print("\nTotal Orders:", len(sales_data))

    print("Total Revenue:", sales_data["revenue"].sum())

    print(
        "Total Units Sold:",
        sales_data["quantity"].sum()
    )