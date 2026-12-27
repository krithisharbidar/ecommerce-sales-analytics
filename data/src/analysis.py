import sqlite3
import pandas as pd
from pathlib import Path

# Database location
PROJECT_DIR = Path(__file__).resolve().parents[2]
DB_PATH = PROJECT_DIR / "ecommerce.db"


def analyse_products():

    # Connect to database
    connection = sqlite3.connect(DB_PATH)

    # Read products table
    df = pd.read_sql_query(
        "SELECT * FROM products",
        connection
    )

    connection.close()

    if df.empty:
        print("No product data found!")
        return

    # 1. Total products
    print("\nTotal Products:", len(df))

    # 2. Average price
    print("\nAverage Price:", df["price"].mean())

    # 3. Most expensive product
    expensive = df.loc[df["price"].idxmax()]

    print("\nMost Expensive Product:")
    print(expensive["product_name"])
    print("Price:", expensive["price"])

    # 4. Cheapest product
    cheapest = df.loc[df["price"].idxmin()]

    print("\nCheapest Product:")
    print(cheapest["product_name"])
    print("Price:", cheapest["price"])

    # 5. Category-wise product count
    print("\nCategory-wise Products:")

    print(df["category"].value_counts())

    # 6. Average rating
    print(
        "\nAverage Rating:",
        df["rating_rate"].mean()
    )

    # 7. Top-rated products
    print("\nTop 5 Rated Products:")

    top_products = df.sort_values(
        by="rating_rate",
        ascending=False
    )

    print(
        top_products[
            ["product_name", "rating_rate"]
        ].head(5)
    )


if __name__ == "__main__":
    analyse_products()