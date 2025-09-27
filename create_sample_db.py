import sqlite3
import pandas as pd
from datetime import datetime, timedelta
import random

def create_sample_database():
    conn = sqlite3.connect('business_data.db')
    cursor = conn.cursor()
    
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS sales (
            id INTEGER PRIMARY KEY,
            date TEXT,
            product_id INTEGER,
            product_name TEXT,
            category TEXT,
            quantity INTEGER,
            unit_price REAL,
            total_sale REAL,
            region TEXT
        )
    ''')
    
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS customers (
            id INTEGER PRIMARY KEY,
            name TEXT,
            email TEXT,
            region TEXT,
            signup_date TEXT
        )
    ''')
    
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS products (
            product_id INTEGER PRIMARY KEY,
            product_name TEXT,
            category TEXT,
            price REAL,
            cost REAL
        )
    ''')
    
    products = [
        (1, 'Laptop Pro', 'Electronics', 1200.00, 800.00),
        (2, 'Wireless Mouse', 'Electronics', 25.99, 15.00),
        (3, 'Office Chair', 'Furniture', 299.99, 180.00),
        (4, 'Desk Lamp', 'Furniture', 45.50, 25.00),
        (5, 'Notebook', 'Stationery', 12.99, 6.50),
        (6, 'Pen Set', 'Stationery', 8.99, 4.00)
    ]
    
    regions = ['North', 'South', 'East', 'West']
    
    cursor.executemany('INSERT INTO products VALUES (?, ?, ?, ?, ?)', products)
    
    sales_data = []
    customer_data = []
    start_date = datetime.now() - timedelta(days=90)
    
    for i in range(1, 501):
        sale_date = start_date + timedelta(days=random.randint(0, 90))
        product = random.choice(products)
        quantity = random.randint(1, 5)
        unit_price = product[3]
        total_sale = quantity * unit_price
        region = random.choice(regions)
        
        sales_data.append((
            i, sale_date.strftime('%Y-%m-%d'), product[0], product[1], 
            product[2], quantity, unit_price, total_sale, region
        ))
    
    for i in range(1, 101):
        signup_date = start_date + timedelta(days=random.randint(0, 90))
        customer_data.append((
            i, f'Customer {i}', f'customer{i}@example.com',
            random.choice(regions), signup_date.strftime('%Y-%m-%d')
        ))
    
    cursor.executemany('INSERT INTO sales VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)', sales_data)
    cursor.executemany('INSERT INTO customers VALUES (?, ?, ?, ?, ?)', customer_data)
    
    conn.commit()
    
    tables = cursor.execute("SELECT name FROM sqlite_master WHERE type='table'").fetchall()
    print("Tables created:", [table[0] for table in tables])
    
    sample_sales = pd.read_sql_query("SELECT * FROM sales LIMIT 5", conn)
    print("\nSample sales data:")
    print(sample_sales)
    
    conn.close()
    print("\nSample database 'business_data.db' created successfully!")

if __name__ == "__main__":
    create_sample_database()