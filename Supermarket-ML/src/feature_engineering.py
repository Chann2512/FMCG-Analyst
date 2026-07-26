import pandas as pd
import numpy as np
from pathlib import Path
import time
import gc
import csv

class FMCGFeatureEngineer:
    def __init__(self, data_path="."):
        self.data_path = Path(data_path)
        
    def load_and_preprocess(self):
        print("=== Step 1: Loading Datasets (Memory Optimized) ===")
        start_time = time.time()
        
        # Load small metadata files
        products = pd.read_csv(self.data_path / "products.csv")
        products.columns = products.columns.str.strip()
        categories = pd.read_csv(self.data_path / "categories.csv")
        categories.columns = categories.columns.str.strip()
        
        self.cat_to_name = dict(zip(categories['CategoryID'], categories['CategoryName']))
        self.prod_to_name = dict(zip(products['ProductID'], products['ProductName']))
        self.prod_to_cat_id = dict(zip(products['ProductID'], products['CategoryID']))
        self.prod_to_cat_name = dict(zip(products['ProductID'], products['CategoryID'].map(self.cat_to_name)))
        self.products = products
        
        # Load large sales file selecting only necessary columns with optimized dtypes
        dtypes = {
            'CustomerID': np.int32,
            'ProductID': np.int16,
            'Quantity': np.int16,
            'Discount': np.float32,
            'TotalPrice': np.float32,
            'SalesDate': 'str',
            'TransactionNumber': 'str'
        }
        sales = pd.read_csv(
            self.data_path / "sales.csv", 
            usecols=['CustomerID', 'ProductID', 'Quantity', 'Discount', 'TotalPrice', 'SalesDate', 'TransactionNumber'],
            dtype=dtypes
        )
        sales.columns = sales.columns.str.strip()
        
        print(f"Loaded required datasets in {time.time() - start_time:.2f} seconds. Sales records: {len(sales):,}")
        return sales

    def engineer_features(self, sales):
        print("\n=== Step 2: Engineering Product Features ===")
        start_time = time.time()
        
        prod_agg = sales.groupby('ProductID').agg({
            'TotalPrice': ['count', 'sum'],
            'Quantity': 'sum',
            'CustomerID': 'nunique',
            'Discount': 'mean'
        })
        prod_agg.columns = ['SalesCount', 'Revenue', 'Quantity', 'UniqueCustomers', 'AverageDiscount']
        prod_agg = prod_agg.reset_index()
        
        prod_meta = self.products[['ProductID', 'Price']].copy()
        prod_meta['Category'] = self.products['ProductID'].map(self.prod_to_cat_name)
        product_features = prod_agg.merge(prod_meta, on='ProductID', how='left')
        product_features = product_features[['ProductID', 'SalesCount', 'Revenue', 'Quantity', 'UniqueCustomers', 'AverageDiscount', 'Category', 'Price']]
        
        product_features.to_csv("product_features.csv", index=False)
        print(f"Saved product_features.csv. Shape: {product_features.shape} in {time.time() - start_time:.2f} seconds.")
        
        print("\n=== Step 3: Engineering Basket Dataset (Direct CSV Streaming) ===")
        start_time = time.time()
        
        # Stream directly to CSV to avoid holding 4.85M string lists in memory
        sales_sorted = sales[['TransactionNumber', 'ProductID']].sort_values('TransactionNumber')
        tx_vals = sales_sorted['TransactionNumber'].values
        prod_vals = sales_sorted['ProductID'].map(self.prod_to_name).values
        
        basket_count = 0
        with open('basket_list.csv', 'w', newline='', encoding='utf-8') as f_out:
            writer = csv.writer(f_out)
            writer.writerow(['InvoiceID', 'Products'])
            
            current_tx = None
            current_items = []
            
            for tx, prod in zip(tx_vals, prod_vals):
                if tx == current_tx:
                    current_items.append(str(prod))
                else:
                    if current_tx is not None:
                        writer.writerow([current_tx, '[' + ','.join(current_items) + ']'])
                        basket_count += 1
                    current_tx = tx
                    current_items = [str(prod)]
                    
            if current_tx is not None:
                writer.writerow([current_tx, '[' + ','.join(current_items) + ']'])
                basket_count += 1
                
        print(f"Saved basket_list.csv. Invoices: {basket_count:,} in {time.time() - start_time:.2f} seconds.")
        
        del sales_sorted, tx_vals, prod_vals
        gc.collect()
        
        print("\n=== Step 4: Engineering Customer Features ===")
        start_time = time.time()
        
        sales['SalesDate'] = pd.to_datetime(sales['SalesDate'], format='%Y-%m-%d %H:%M:%S', errors='coerce')
        max_sales_date = sales['SalesDate'].max()
        sales['CategoryID'] = sales['ProductID'].map(self.prod_to_cat_id).astype(np.int16)
        
        print("Grouping core customer metrics...")
        cust_agg = sales.groupby('CustomerID').agg({
            'TotalPrice': 'sum',
            'TransactionNumber': 'nunique',
            'Quantity': 'sum',
            'Discount': 'mean',
            'SalesDate': 'max',
            'ProductID': 'nunique',
            'CategoryID': 'nunique'
        })
        
        cust_agg = cust_agg.rename(columns={
            'TotalPrice': 'TotalRevenue',
            'TransactionNumber': 'TotalOrders',
            'Quantity': 'TotalQuantity',
            'Discount': 'DiscountRate',
            'ProductID': 'UniqueProduct',
            'CategoryID': 'UniqueCategory'
        })
        
        cust_agg['AverageOrderValue'] = cust_agg['TotalRevenue'] / cust_agg['TotalOrders']
        cust_agg['Recency'] = (max_sales_date - cust_agg['SalesDate']).dt.days
        cust_agg['Frequency'] = cust_agg['TotalOrders']
        cust_agg['Monetary'] = cust_agg['TotalRevenue']
        cust_agg = cust_agg.drop(columns=['SalesDate']).reset_index()
        
        print("Computing Favorite Category per customer...")
        cust_cat_qty = sales.groupby(['CustomerID', 'CategoryID'])['Quantity'].sum().reset_index()
        cust_cat_qty = cust_cat_qty.sort_values(['CustomerID', 'Quantity'], ascending=[True, False])
        fav_cat = cust_cat_qty.drop_duplicates('CustomerID')[['CustomerID', 'CategoryID']].rename(columns={'CategoryID': 'FavCatID'})
        del cust_cat_qty
        gc.collect()
        
        print("Computing Favorite Product per customer...")
        cust_prod_qty = sales.groupby(['CustomerID', 'ProductID'])['Quantity'].sum().reset_index()
        cust_prod_qty = cust_prod_qty.sort_values(['CustomerID', 'Quantity'], ascending=[True, False])
        fav_prod = cust_prod_qty.drop_duplicates('CustomerID')[['CustomerID', 'ProductID']].rename(columns={'ProductID': 'FavProdID'})
        del cust_prod_qty
        gc.collect()
        
        customer_features = cust_agg.merge(fav_cat, on='CustomerID', how='left')
        customer_features = customer_features.merge(fav_prod, on='CustomerID', how='left')
        
        del cust_agg, fav_cat, fav_prod
        gc.collect()
        
        print("Mapping Favorite names...")
        customer_features['FavoriteCategory'] = customer_features['FavCatID'].map(self.cat_to_name)
        customer_features['FavoriteProduct'] = customer_features['FavProdID'].map(self.prod_to_name)
        
        customer_cols = [
            'CustomerID', 'TotalRevenue', 'TotalOrders', 'TotalQuantity', 'AverageOrderValue', 
            'Recency', 'Frequency', 'Monetary', 'UniqueCategory', 'UniqueProduct', 
            'FavoriteCategory', 'FavoriteProduct', 'DiscountRate'
        ]
        customer_features = customer_features[customer_cols]
        customer_features.to_csv("customer_features.csv", index=False)
        print(f"Saved customer_features.csv. Shape: {customer_features.shape} in {time.time() - start_time:.2f} seconds.")
        
        print("\n=== Step 5: Generating Basket Encoded Sample (10,000 rows) ===")
        start_time = time.time()
        
        sampled_tx = sales['TransactionNumber'].drop_duplicates().sample(n=10000, random_state=42)
        sampled_df = sales[sales['TransactionNumber'].isin(sampled_tx)][['TransactionNumber', 'ProductID']].copy()
        sampled_df['ProductName'] = sampled_df['ProductID'].map(self.prod_to_name)
        basket_encoded = pd.crosstab(sampled_df['TransactionNumber'], sampled_df['ProductName'])
        basket_encoded = basket_encoded.reset_index().rename(columns={'TransactionNumber': 'InvoiceID'})
        basket_encoded.to_csv("basket_encoded_sample.csv", index=False)
        print(f"Saved basket_encoded_sample.csv. Shape: {basket_encoded.shape} in {time.time() - start_time:.2f} seconds.")
        
        print("\n=== Feature Engineering Complete ===")

if __name__ == "__main__":
    engineer = FMCGFeatureEngineer()
    master = engineer.load_and_preprocess()
    engineer.engineer_features(master)
