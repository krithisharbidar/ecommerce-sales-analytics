
import pandas as pd

def clean_products(df):

    # Select only useful columns
    df = df[
        ["id", "title", "price", "category", "rating"]
    ].copy()

    # Rename columns
    df = df.rename(columns={
        "id": "product_id",
        "title": "product_name"
    })

    # Remove duplicate products
    df = df.drop_duplicates(subset="product_id")

    # Remove missing values
    df = df.dropna()

    # Convert price into numeric format
    df["price"] = pd.to_numeric(
        df["price"], errors="coerce"
    )

    # Remove invalid prices
    df = df.dropna(subset=["price"])
    df = df[df["price"] >= 0]

    return df

if __name__ == "__main__":

    from api import fetch_products

    products = fetch_products()

    cleaned_data = clean_products(products)

    print("\nCleaned Product Data:")
    print(cleaned_data.head())

    print("\nTotal Clean Products:", len(cleaned_data))