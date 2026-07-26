# Customer Segmentation & Priority Matrix Report

This document provides a detailed breakdown of the 4 customer clusters identified in the FMCG dataset (2,350,000 customers, $1.41 Billion revenue), structured in alignment with the **Customer Priority Matrix** framework.

---

## 1. Customer Priority Matrix (4-Quadrant Framework)

The Customer Priority Matrix categorizes customers across two key behavioral axes:
- **X-Axis**: **Average Monetary ($)** (Threshold Line: ~$450)
- **Y-Axis**: **Average Recency (days)** (Threshold Line: ~60 days)

```
                     HIGH RECENCY (Inactive / Lapsing)
                                  |
            [MONITOR]             |            [WIN-BACK]
      Cluster 1: At-Risk Low      |   Cluster 3: Occasional High
         (11.6% Cust | 2.2% Rev)  |     (35.5% Cust | 44.8% Rev)
                                  |
  LOW MONETARY -------------------+------------------- HIGH MONETARY
  (< $450)                        |                    (> $450)
            [GROW]                |            [RETAIN]
     Cluster 2: Price Sensitive   |     Cluster 0: VIP Champions
         (31.7% Cust | 6.6% Rev)  |     (21.2% Cust | 46.4% Rev)
                                  |
                     LOW RECENCY (Active / Recent)
```

---

## 2. Executive Segmentation Summary

| Segment Name | Cluster | Color / Badge | Segmentation Logic (Criteria) | Customer Share | Revenue Share | Strategic Summary |
| :--- | :---: | :---: | :--- | :---: | :---: | :--- |
| **VIP Champions** | Cluster 0 | 🟢 **Retain** | `Top Spend (> $1,000)` `High Freq (3-5 orders)` `Active (Recency ~53d)` | **21.2%** *(497,894)* | **46.4%** *($656.7M)* | **Largest Revenue Driver** – Generates nearly half of all company revenue. Must protect & reward. |
| **Occasional High-Value** | Cluster 3 | 🟠 **Win-back** | `High Spend ($500-$1,000)` `Repeat Buyers (2-3 orders)` `Lapsing (Recency ~86d)` | **35.5%** *(833,856)* | **44.8%** *($634.4M)* | **Largest Revenue Opportunity** – High-value past spenders currently at risk of churning. High win-back value. |
| **Price Sensitive** | Cluster 2 | 🔵 **Grow** | `Low Spend (< $300)` `Single/Low Order (1-2 orders)` `Very Active (Recency ~24d)` | **31.7%** *(745,333)* | **6.6%** *($93.1M)* | **Core Active Growth Base** – Highly active recent buyers with lower basket size. Target for upselling & cross-selling. |
| **At-Risk Low-Spenders** | Cluster 1 | ⚪ **Monitor** | `Low Spend (< $200)` `Single Order (1 order)` `Inactive (Recency ~148d)` | **11.6%** *(272,917)* | **2.2%** *($30.8M)* | **Lowest Priority** – Inactive one-time low spenders. Automate low-cost re-engagement; do not overspend marketing budget. |

---

## 3. Detailed Cluster Descriptions & Actionable Strategies

### 🟢 Cluster 0: VIP Champions
* **Priority Strategy**: **RETAIN** (Protect & Reward)
* **Customer Share**: **21.2%** (497,894 customers)
* **Revenue Contribution**: **46.4%** ($656,724,500)
* **Behavioral Metrics**:
  - **Avg Monetary**: **$1,319.00**
  - **Avg Recency**: **52.9 days** (Active)
  - **Avg Frequency**: **3.53 orders**
  - **Avg Order Value (AOV)**: **$387.01**
* **Customer Profile**:
  These are your most loyal and profitable customers. They buy frequently, build large shopping baskets, and generate almost half of total company sales despite making up only a fifth of the customer base.
* **Commercial Action Plan**:
  - **VIP Loyalty Tier**: Grant exclusive perks (free express shipping, dedicated support hotline, early access to new product lines).
  - **Surprise & Delight**: Send personalized thank-you rewards, birthday gifts, or VIP-only promotional events.
  - **Proactive Care**: Monitor purchasing intervals to immediately address any drop in activity before they churn.

---

### 🟠 Cluster 3: Occasional High-Value (Lapsing High Spenders)
* **Priority Strategy**: **WIN-BACK** (Re-engage & Retain)
* **Customer Share**: **35.5%** (833,856 customers)
* **Revenue Contribution**: **44.8%** ($634,359,600)
* **Behavioral Metrics**:
  - **Avg Monetary**: **$760.75**
  - **Avg Recency**: **85.6 days** (Lapsing / ~3 months inactive)
  - **Avg Frequency**: **2.39 orders**
  - **Avg Order Value (AOV)**: **$328.70**
* **Customer Profile**:
  High-potential customers who purchased multiple high-value baskets earlier in the year but haven't placed an order in the last 2 to 3 months. Representing **44.8% of total revenue**, this is your single largest financial opportunity.
* **Commercial Action Plan**:
  - **Targeted Win-Back Campaigns**: Launch automated multi-channel re-engagement (email, SMS, app push) offering limited-time incentives (e.g., "We miss you – $15 off your next order").
  - **Personalized Recommendations**: Highlight products complementary to their previous high-value purchases.
  - **Feedback Survey**: Send a short 1-minute survey to understand why they haven't reordered recently.

---

### 🔵 Cluster 2: Price Sensitive (Active Growth Prospects)
* **Priority Strategy**: **GROW** (Upsell & Cross-sell)
* **Customer Share**: **31.7%** (745,333 customers)
* **Revenue Contribution**: **6.6%** ($93,092,060)
* **Behavioral Metrics**:
  - **Avg Monetary**: **$124.90**
  - **Avg Recency**: **24.3 days** (Very Active)
  - **Avg Frequency**: **1.11 orders**
  - **Avg Order Value (AOV)**: **$114.73**
* **Customer Profile**:
  Recent buyers who shop frequently or responded to promotional discounts, but currently spend small amounts per order ($114.73 AOV). Because they are actively engaged (Recency ~24 days), they hold strong growth potential.
* **Commercial Action Plan**:
  - **Basket Size Expansion**: Offer volume threshold discounts (e.g., "Spend $150 to get 10% off & Free Delivery").
  - **Cross-Selling & Bundles**: Recommend complementary FMCG categories (e.g., pairing household cleaners with personal care).
  - **Nurture Drip Series**: Automated post-purchase emails highlighting product usage guides and popular items to drive 2nd purchase.

---

### ⚪ Cluster 1: At-Risk Low Spenders (Lapsed Customers)
* **Priority Strategy**: **MONITOR** (Low-Cost Automation)
* **Customer Share**: **11.6%** (272,917 customers)
* **Revenue Contribution**: **2.2%** ($30,801,460)
* **Behavioral Metrics**:
  - **Avg Monetary**: **$112.86**
  - **Avg Recency**: **147.9 days** (Inactive > 4-5 months)
  - **Avg Frequency**: **1.02 orders**
  - **Avg Order Value (AOV)**: **$110.12**
* **Customer Profile**:
  One-time low-value buyers who haven't returned in nearly 5 months. They represent the smallest share of revenue (2.2%) and have low re-engagement responsiveness.
* **Commercial Action Plan**:
  - **Automated Low-Cost Touchpoints**: Include them only in mass automated email campaigns or seasonal discount blasts.
  - **Marketing Budget Discipline**: Avoid spending high customer-acquisition or paid retargeting budget on this segment.
  - **Win-Back Threshold**: Retrain marketing filters to deprioritize contacts after 180+ days of inactivity unless triggered by organic visits.
