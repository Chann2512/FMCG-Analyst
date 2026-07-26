# **Supermarket FMCG Customer Analytics & Machine Learning Project**

This repository contains a modularized, production-ready implementation of a multi-stage customer data analytics and machine learning pipeline optimized for Fast-Moving Consumer Goods (FMCG) transaction datasets.

Focusing on a supermarket consumer base of **2,350,000 unique customers** and **10.98 Million transaction records** generating **$1.41 Billion in revenue**, this project leverages state-of-the-art unsupervised learning, matrix factorization, and association mining models to transform transactional logs into actionable corporate strategy. The codebase has been fully reorganized from monolithic notebook logic into clean, reusable Python modules (`src/`), step-by-step notebooks (`notebooks/`), and an interactive Streamlit application (`dashboard/`).

---

## 🏢 Business Context: The FMCG Customer Retention Challenge

Managing customer lifetime value (CLV), churn risk, and cross-selling in the high-volume FMCG retail sector is critical. 

### The Problem:
* **The "Aggregate Metric Blindspot":** Standard retail metrics, such as overall customer counts or average spend, completely mask behavioral drift. High-value loyalty customers might slowly drift away, but their churn signal is drowned out by the volume of new, low-value shoppers.
* **Cold Start & Recommender Frictions:** Without a personalized recommendation engine, supermarkets miss out on massive cross-selling opportunities, leading to lower Average Order Values (AOV) and flat revenue growth.
* **Invisible Basket Associations:** Manual placement of products in physical stores or online catalogs ignores deep co-purchase patterns (e.g., which item triggers a purchase of another), reducing potential basket conversions.

### The Objective:
To build an end-to-end customer analytics and machine learning pipeline that:
1. **Segments the customer base** into 4 distinct quadrants of the Customer Priority Matrix (using K-Means clustering on RFM features) to target marketing budgets efficiently.
2. **Predicts highly relevant items** for cross-selling (using Item-Based Collaborative Filtering and Matrix Factorization).
3. **Mines transaction-level co-purchases** (using the Apriori algorithm) to design high-converting product bundles.

---

## ⚙️ Core Architecture & ML Framework

The project implements a modular analytics pipeline utilizing:
* **K-Means Clustering & PCA** for customer behavioral profiling and 3D boundary visualizations.
* **Singular Value Decomposition (SVD)** for matrix factorization recommendations.
* **Apriori Association Rule Mining** to discover co-purchase basket rules.
* **Streamlit Dashboard** to present cross-selling bundles and recommendation engines in real-time.

---

## 📂 Repository Structure

The project directory structure is laid out as follows:

```
Supermarket-ML/
│
├── README.md               # Project guide and execution documentation (Markdown)
├── README.txt              # Project guide in TXT format for easy GitHub pasting
│
├── data/
│   ├── raw/                # Unmodified raw source datasets and SQL database
│   │   ├── customers.csv           # Raw customer details (2.35M rows)
│   │   ├── products.csv            # Catalog of FMCG items & prices
│   │   ├── categories.csv          # Catalog categories mapping
│   │   ├── cities.csv              # City listings
│   │   ├── countries.csv           # Country listings
│   │   ├── employees.csv           # Salesperson listings
│   │   ├── sales.csv               # Transactional sales database (10.98M rows)
│   │   └── fmcg.db                 # SQLite Relational Database of the schema
│   │
│   └── processed/          # Intermediate processed and engineered datasets
│       ├── customer_features.csv   # Customer-level RFM and behavioral metrics
│       ├── product_features.csv    # Product-level aggregate sales and revenue metrics
│       ├── basket_list.csv         # Grouped daily basket lists per customer
│       ├── basket_encoded_sample.csv # One-hot transaction encoding of a 10K sample
│       └── association_rules.csv   # Mined Apriori association rule values
│
├── src/                    # Reusable Python source code modules
│   ├── preprocessing.py    # Missing values cleaning and table deduplication
│   ├── feature_engineering.py  # High-performance memory-optimized RFM builder
│   ├── segmentation.py     # StandardScaler, KMeans, and PCA projection code
│   ├── recommendation.py   # Matrix factorization & SVD collaborative filtering
│   └── market_basket.py    # Apriori rule mining on sparse binary coo_matrix
│
├── notebooks/              # Step-by-step pipeline Jupyter Notebooks
│   ├── 01_EDA.ipynb            # Data loading, schema validation, and cleaning
│   ├── 02_Segmentation.ipynb   # Customer clustering and silhouette optimal K analysis
│   ├── 03_Recommendation.ipynb # SVD model training, Precision@K, and Recall@K evaluation
│   └── 04_MarketBasket.ipynb   # Market Basket Analysis & association rules mining
│
├── dashboard/
│   └── app.py              # Interactive Streamlit app for bundle recommendation
│
└── reports/
    └── segmentation_report.md  # Customer Priority Matrix & Segment description
```

---

## 🛠️ Installation & Setup

1. **Activate Virtual Environment** (Make sure Python 3.10+ is installed):
   ```powershell
   python -m venv .venv
   .venv\Scripts\Activate.ps1
   ```

2. **Install Core Dependencies**:
   ```powershell
   pip install pandas numpy scikit-learn scipy mlxtend streamlit matplotlib seaborn
   ```

3. **Run Web Dashboard**:
   Ensure you are in the project root folder and execute:
   ```powershell
   cd dashboard
   streamlit run app.py
   ```

---

## ⚙️ Python Modules in `src/`

| Module | Description | Core Class / Functions |
|---|---|---|
| **`preprocessing.py`** | Memory-optimized data loading, missing value handling, and duplicate cleaning. | `DataPreprocessor`, `handle_missing()`, `remove_duplicate()` |
| **`feature_engineering.py`** | Streamlined builder using `csv.writer` to aggregate Recency, Frequency, Monetary, AOV, and Favorite Products/Categories. | `FMCGFeatureEngineer`, `load_and_preprocess()`, `engineer_features()` |
| **`segmentation.py`** | StandardScaler normalizer, KMeans clustering fitter, and PCA 3D projection coordinator. | `CustomerSegmenter`, `fit_predict()` |
| **`recommendation.py`** | Builds interaction matrices, trains SVD, and predicts user ratings. | `CollaborativeFilteringRecommender`, `build_interaction_matrix()`, `fit_svd()` |
| **`market_basket.py`** | Mins transaction-level baskets via sparse coo_matrix and mlxtend's Apriori. | `MarketBasketAnalyzer`, `mine_rules()` |

---

## 🔄 Notebook Execution Sequence

Run the notebooks sequentially under the `notebooks/` directory:

1. **`01_EDA.ipynb`**: Performs schema validations, datatype checks, identifies missing records, and standardizes data.
2. **`02_Segmentation.ipynb`**: Fits KMeans on RFM parameters, evaluates optimal K using Elbow and Silhouette analysis, and maps 4 target quadrants.
3. **`03_Recommendation.ipynb`**: Builds User-Product matrix, splits train/test users, executes SVD collaborative filtering, and computes Precision@K.
4. **`04_MarketBasket.ipynb`**: Mins basket-level co-purchases to find rules with high Support, Confidence, and Lift.

---

## 📊 Analytical Insights (Key Findings)

Deploying this pipeline across **2,350,000 customers** and **10.98M transaction records** yielded critical corporate intelligence:

### 🟢 VIP Champions (Cluster 0) - *Retain Strategy*
* **Core Metrics:** AOV = **$387.01**, Frequency = **3.53 orders**, Recency = **52.9 days**.
* **Key Finding:** Represents only **21.2% of the customer base** but generates a massive **46.4% of total revenue ($656.7 Million)**. This is your brand's core financial anchor.

### 🟠 Occasional High-Value (Cluster 3) - *Win-back Strategy*
* **Core Metrics:** AOV = **$328.70**, Frequency = **2.39 orders**, Recency = **85.6 days**.
* **Key Finding:** Represents **35.5% of customers** contributing **44.8% of total revenue ($634.4 Million)**. They spent heavily earlier in the year but have been inactive for ~3 months. They represent the largest single win-back opportunity in the portfolio.

### 🔵 Price Sensitive (Cluster 2) - *Grow Strategy*
* **Core Metrics:** AOV = **$114.73**, Frequency = **1.11 orders**, Recency = **24.3 days**.
* **Key Finding:** Represents **31.7% of customers** but contributes only **6.6% of revenue**. They are very active and bought recently, but build low-value baskets. This is your primary target for cross-selling and upselling.

### ⚪ At-Risk Low-Spenders (Cluster 1) - *Monitor Strategy*
* **Core Metrics:** AOV = **$110.12**, Frequency = **1.02 orders**, Recency = **147.9 days**.
* **Key Finding:** Represents **11.6% of customers** and only **2.2% of revenue**. They are single-time low spenders who haven't bought in nearly 5 months.

---



## 📊 Power BI Dashboard

To complement the machine learning pipeline, an interactive Power BI dashboard was developed to provide business insights through four report pages.

### 1. Overview Dashboard
The Overview page summarizes the company's overall performance through executive KPIs, monthly sales trends, top-performing categories, and a geographic revenue map. It serves as the main entry point for monitoring business performance.

> ![Overview](https://github.com/Chann2512/FMCG-Analyst/blob/main/FMCG%20Visualization%201.png)

### 2. Product Analytics Dashboard
This page analyzes product performance by identifying top-selling and low-performing products, comparing revenue against order volume, and using a Pareto chart to highlight the categories contributing most of the total revenue.

> ![Products](https://github.com/Chann2512/FMCG-Analyst/blob/main/FMCG%20Visualization%202.png)

### 3. Employee Performance Dashboard
The Employee dashboard evaluates operational efficiency through metrics such as revenue per employee, processed orders, average working days, and employee demographics, together with detailed employee rankings.
 
> ![Employees](https://github.com/Chann2512/FMCG-Analyst/blob/main/FMCG%20Visualization%203.png)

### 4. Customer Segmentation Dashboard
This dashboard visualizes the K-Means customer segmentation results using RFM features. It presents customer clusters, revenue contribution, repeat purchase behavior, and a Customer Priority Matrix to support retention and marketing strategies.

> ![Customer Segmentation](https://github.com/Chann2512/FMCG-Analyst/blob/main/FMCG%20Visualization%204.png)


## 📈 Executive Insights & Actionable Strategy

Deploying this pipeline across the analytical framework generated key operational insights:

* **Insight 1 - Core Customer Stability:** Protect Cluster 0 (VIPs) at all costs. A 5% drop in this cluster translates to an immediate $32.8M loss in company revenue.
* **Insight 2 - Win-Back Opportunities:** Cluster 3 (Occasional High-Value) represents a massive $634.4M in outstanding lapsing value. Re-engaging even 10% of this cluster yields $63.4M in recovered sales.
* **Insight 3 - Growth Opportunities:** Cluster 2 (Price Sensitive) is highly engaged (bought ~24 days ago). Target them with automated bundle deals to push their average basket size past the $150 mark.

---

## 🎯 Strategic Action Roadmap

### 📦 Short-Term Operations
* Implement automated email and SMS win-back campaigns targeting Cluster 3 (Occasional High-Value) using $15-off coupons.
* Target Cluster 2 (Price Sensitive) with volume threshold deals (e.g. "Add $35 more to get Free Delivery") at digital checkouts.

### 📊 Mid-Term Scaling
* Deploy the SVD recommendation engine into the online storefront.
* Use mined association rules to place co-purchased items (e.g. shampoo and conditioner) on adjacent physical shelves.

### 💼 Long-Term Vision
* Integrate customer priority quadrants directly into corporate CRM databases.
* Optimize inventory planning by forecasting segment-specific demand cycles during annual mega-sale periods.

---
## 🔗 Live Dashboard

👉 [View on Power BI](https://app.powerbi.com/groups/me/reports/4c36017f-6020-4e4a-883b-41d3c7e53d20?ctid=be8329a7-7218-49a3-9ac1-d7b954563f39&pbi_source=linkShare)
