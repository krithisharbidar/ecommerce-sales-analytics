
import requests
import pandas as pd

# API URL
API_URL = "https://fakestoreapi.com/products"

def fetch_products():

    try:
        # Send GET request to API
        response = requests.get(API_URL, timeout=15)

        # Check if request was successful
        response.raise_for_status()

        # Convert JSON response into Python data
        products = response.json()

        # Convert data into DataFrame
        df = pd.DataFrame(products)

        print("Products fetched successfully!")
        print("Total products:", len(df))

        return df

    except requests.exceptions.RequestException as error:

        print("API Error:", error)
        return pd.DataFrame()

if __name__ == "__main__":

    products_df = fetch_products()

    print("\nProduct Details:")
    print(products_df.head())