import pandas as pd
import numpy as np
from mlxtend.frequent_patterns import apriori, association_rules
from scipy.sparse import coo_matrix

class MarketBasketAnalyzer:
    def __init__(self, min_support=0.001, min_confidence=0.1):
        self.min_support = min_support
        self.min_confidence = min_confidence
        
    def mine_rules(self, sales_df, min_lift=1.0):
        # Build transaction matrix
        basket_keys = pd.Index(zip(sales_df['CustomerID'], sales_df['SalesDate_Day']))
        sales_df['basket_id'], uniques = pd.factorize(basket_keys)
        
        product_idx = pd.Index(sales_df['ProductName'].unique())
        prod_code, prod_uniques = pd.factorize(sales_df['ProductName'])
        
        row = sales_df['basket_id'].values
        col = prod_code
        val = np.ones(len(sales_df), dtype=bool)
        
        onehot = coo_matrix((val, (row, col)), shape=(len(uniques), len(prod_uniques))).toarray()
        onehot_df = pd.DataFrame(onehot, columns=prod_uniques)
        
        # Apriori
        frequent_itemsets = apriori(onehot_df, min_support=self.min_support, use_colnames=True)
        rules = association_rules(frequent_itemsets, metric="confidence", min_threshold=self.min_confidence)
        rules = rules[rules['lift'] >= min_lift]
        return rules
