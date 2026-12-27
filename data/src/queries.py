import sqlite3
from pathlib import Path

# Database location
PROJECT_DIR = Path(__file__).resolve().parents[2]
DB_PATH = PROJECT_DIR / "ecommerce.db"


def run_queries():

    connection = sqlite3.connect(DB_PATH)

    cursor = connection.cursor()

    # Query 1: Total number of products
    cursor.execute("""
        SELECT COUNT(*)
        FROM products
    """)

    print("\nTotal Products:")
    print(cursor.fetchone()[0])

    # Query 2: Average product price
    cursor.execute("""
        SELECT AVG(price)
        FROM products
    """)

    print("\nAverage Product Price:")
    print(cursor.fetchone()[0])

    # Query 3: Most expensive product
    cursor.execute("""
        SELECT product_name, price
        FROM products
        ORDER BY price DESC
        LIMIT 1
    """)

    print("\nMost Expensive Product:")
    print(cursor.fetchone())

    # Query 4: Category-wise product count
    cursor.execute("""
        SELECT category, COUNT(*)
        FROM products
        GROUP BY category
    """)

    print("\nCategory-wise Products:")

    for row in cursor.fetchall():
        print(row)

    # Query 5: Products with rating above 4
    cursor.execute("""
        SELECT product_name, rating_rate
        FROM products
        WHERE rating_rate > 4
        ORDER BY rating_rate DESC
    """)

    print("\nHighly Rated Products:")

    for row in cursor.fetchall():
        print(row)

    connection.close()


if __name__ == "__main__":
    run_queries()