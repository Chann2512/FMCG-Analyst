import pandas as pd
import numpy as np
from pathlib import Path

class DataPreprocessor:
    def __init__(self, data_path="data/raw"):
        self.data_path = Path(data_path)

    def load_data(self):
        self.sales = pd.read_csv(self.data_path / "sales.csv")
        self.customers = pd.read_csv(self.data_path / "customers.csv")
        self.products = pd.read_csv(self.data_path / "products.csv")
        self.categories = pd.read_csv(self.data_path / "categories.csv")
        self.employees = pd.read_csv(self.data_path / "employees.csv")
        self.cities = pd.read_csv(self.data_path / "cities.csv")
        self.countries = pd.read_csv(self.data_path / "countries.csv")
        print("Loaded all datasets successfully.")

    @staticmethod
    def handle_missing(df):
        for col in df.columns:
            if df[col].dtype == "object":
                df[col] = df[col].fillna("Unknown")
            else:
                df[col] = df[col].fillna(df[col].median())
        return df

    @staticmethod
    def remove_duplicate(df):
        return df.drop_duplicates()

    def run(self, output_path="data/processed"):
        output_dir = Path(output_path)
        output_dir.mkdir(parents=True, exist_ok=True)
        self.load_data()
        self.sales = self.remove_duplicate(self.handle_missing(self.sales))
        self.customers = self.remove_duplicate(self.handle_missing(self.customers))
        self.sales.columns = self.sales.columns.str.strip()
        self.customers.columns = self.customers.columns.str.strip()
        
        # Save preprocessed
        self.sales.to_csv(output_dir / "sales_clean.csv", index=False)
        self.customers.to_csv(output_dir / "customers_clean.csv", index=False)
        print("Preprocessing finished. Saved clean sales and customer tables.")
