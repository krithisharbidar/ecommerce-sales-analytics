# E-Commerce Sales Analytics Using Python and API

## Project Overview
This project analyses e-commerce product and simulated sales data using Python, SQL, and data visualization tools.

Product information is collected from the Fake Store API, cleaned using Pandas, and stored in an SQLite database. Simulated sales transactions are then generated for analysis.

## Technologies Used
- Python
- Pandas
- Requests
- SQLite
- SQL
- Streamlit
- Plotly

## Project Features
1. Fetch product data from an API.
2. Clean and transform product data.
3. Store product information in an SQLite database.
4. Perform SQL queries.
5. Generate simulated sales transactions.
6. Analyse revenue, orders, and product performance.
7. Display insights through an interactive dashboard.

## Project Structure

```text
E-COMMERCE SALES/
│
├── data/
│   └── src/
│       ├── api.py
│       ├── cleaning.py
│       ├── database.py
│       ├── analysis.py
│       ├── queries.py
│       ├── sales.py
│       └── sales_analysis.py
│
├── app.py
├── dashboard.py
├── ecommerce.db
├── requirements.txt
└── README.md
```

## How to Run

Install the required libraries:

```bash
pip install -r requirements.txt
```

Run the project pipeline:

```bash
python app.py
```

Launch the dashboard:

```bash
streamlit run dashboard.py
```

## Data Note
The Fake Store API provides sample product information. Sales transactions in this project are synthetically generated for educational and analytical purposes. They are not real customer transactions.

## Project Objective
To understand how APIs, Python, SQL, data cleaning, data analysis, and dashboards work together in a practical data analytics project.