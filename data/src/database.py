
import sqlite3
from pathlib import Path

from api import fetch_products
from cleaning import clean_products

# Find the main project folder
PROJECT_DIR = Path(__file__).resolve().parents[2]

# Database location
DB_PATH = PROJECT_DIR / "ecommerce.db"

def save_products(df):

    # Make a copy of the data
    df = df.copy()

    # Convert nested rating dictionary into separate columns
    if "rating" in df.columns:
        df["rating_rate"] = df["rating"].apply(
            lambda x: x.get("rate") if isinstance(x, dict) else None
        )

        df["rating_count"] = df["rating"].apply(
            lambda x: x.get("count") if isinstance(x, dict) else None
        )

        df = df.drop(columns=["rating"])

    # Connect to SQLite database
    connection = sqlite3.connect(DB_PATH)

    # Save data into a table
    df.to_sql(
        "products",
        connection,
        if_exists="replace",
        index=False
    )

    connection.close()

    print("Products saved successfully!")
    print("Database location:", DB_PATH)

if __name__ == "__main__":

    products = fetch_products()

    cleaned_data = clean_products(products)

    save_products(cleaned_data)