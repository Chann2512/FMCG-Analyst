import os
import streamlit as st
import pandas as pd
import numpy as np
import sqlite3

# Set page config for a premium look
st.set_page_config(
    page_title="FMCG Recommender System & Market Basket Analytics",
    page_icon="🛒",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Custom Styling (Teal/Indigo palette)
st.markdown("""
    <style>
        .main {
            background-color: #f8fafc;
        }
        .metric-card {
            background-color: white;
            border-radius: 12px;
            padding: 16px;
            box-shadow: 0 4px 6px -1px rgb(0 0 0 / 0.05), 0 2px 4px -2px rgb(0 0 0 / 0.05);
            border-left: 5px solid #0f766e;
            margin-bottom: 12px;
        }
        .metric-title {
            font-size: 14px;
            color: #64748b;
            font-weight: 600;
        }
        .metric-value {
            font-size: 24px;
            color: #0f766e;
            font-weight: 700;
            margin: 4px 0;
        }
        .metric-desc {
            font-size: 12px;
            color: #94a3b8;
        }
        .rec-card {
            background-color: white;
            border-radius: 12px;
            padding: 20px;
            box-shadow: 0 10px 15px -3px rgb(0 0 0 / 0.05);
            border: 1px solid #e2e8f0;
            transition: transform 0.2s;
            margin-bottom: 20px;
        }
        .rec-card:hover {
            transform: translateY(-4px);
            border-color: #0f766e;
        }
        .rec-title {
            font-size: 18px;
            color: #1e293b;
            font-weight: bold;
            margin-bottom: 8px;
        }
        .badge {
            background-color: #ccfbf1;
            color: #0f766e;
            padding: 4px 8px;
            border-radius: 9999px;
            font-size: 12px;
            font-weight: 600;
            display: inline-block;
            margin-right: 8px;
        }
        .rule-text {
            font-size: 14px;
            color: #475569;
            font-style: italic;
        }
    </style>
""", unsafe_allow_html=True)

# Cache rule loading
@st.cache_data
def load_rules():
    try:
        conn = sqlite3.connect('data/raw/fmcg.db' if os.path.exists('data/raw/fmcg.db') else '../data/raw/fmcg.db' if os.path.exists('../data/raw/fmcg.db') else 'fmcg.db', check_same_thread=False)
        df = pd.read_sql_query('SELECT * FROM association_rules', conn)
        conn.close()
        # Clean antecedent/consequent formatting if they are string representations of frozensets
        if 'antecedents_str' not in df.columns:
            df['antecedents_str'] = df['antecedents'].apply(lambda x: str(eval(x)).replace("{'", "").replace("'}", "") if isinstance(x, str) else str(x))
        if 'consequents_str' not in df.columns:
            df['consequents_str'] = df['consequents'].apply(lambda x: str(eval(x)).replace("{'", "").replace("'}", "") if isinstance(x, str) else str(x))
        return df
    except Exception as e:
        st.error(f"Error loading association rules: {e}")
        return pd.DataFrame()

@st.cache_data
def load_products_popularity():
    try:
        # Load popularity based on top selling products in database
        conn = sqlite3.connect('data/raw/fmcg.db' if os.path.exists('data/raw/fmcg.db') else '../data/raw/fmcg.db' if os.path.exists('../data/raw/fmcg.db') else 'fmcg.db', check_same_thread=False)
        query = """
            SELECT p.ProductName, COUNT(s.ProductID) as sales_count
            FROM sales s
            JOIN products p ON s.ProductID = p.ProductID
            GROUP BY s.ProductID
            ORDER BY sales_count DESC
            LIMIT 10
        """
        popular_df = pd.read_sql_query(query, conn)
        conn.close()
        return popular_df['ProductName'].tolist()
    except Exception as e:
        # Static fallback if database load fails
        return ["Bread - Whole Wheat", "Yogurt - Plain", "Milk - Whole", "Soda - Cola", "Chips - Potato"]

rules_df = load_rules()
popular_products = load_products_popularity()

# Header Section
st.title("🛒 FMCG Smart Cross-Selling Recommender")
st.markdown("Discover which products are bought together and generate targeted bundle offers, cross-merchandising, and promotions.")

# Sidebar Filters
st.sidebar.header("⚙️ Rules Filtering Config")
if not rules_df.empty:
    min_support = st.sidebar.slider("Minimum Support", 
                                    float(rules_df['support'].min()), 
                                    float(rules_df['support'].max()), 
                                    float(rules_df['support'].min()), 
                                    step=0.000001, 
                                    format="%.6f")
    min_confidence = st.sidebar.slider("Minimum Confidence", 
                                       float(rules_df['confidence'].min()), 
                                       float(rules_df['confidence'].max()), 
                                       float(rules_df['confidence'].min()), 
                                       step=0.01)
    min_lift = st.sidebar.slider("Minimum Lift", 
                                 float(rules_df['lift'].min()), 
                                 float(rules_df['lift'].max()), 
                                 float(rules_df['lift'].min()), 
                                 step=0.1)

    filtered_rules = rules_df[
        (rules_df['support'] >= min_support) & 
        (rules_df['confidence'] >= min_confidence) & 
        (rules_df['lift'] >= min_lift)
    ]
else:
    filtered_rules = pd.DataFrame()

# Tabs Layout
tab1, tab2, tab3 = st.tabs(["💡 Cross-Selling Recommender", "🔍 Rules Explorer", "📊 Visual Analytics"])

# Tab 1: Recommender UI
with tab1:
    st.subheader("🛍️ Product-to-Product Recommendations")
    st.write("Select a product to find items that are most frequently purchased alongside it in a single shopping session.")

    if not rules_df.empty:
        # Get all unique products that appear as antecedents
        all_antecedents = sorted(rules_df['antecedents_str'].unique())
        selected_product = st.selectbox("👉 Chọn sản phẩm đã mua (Select your item):", all_antecedents)

        if selected_product:
            # Filter rules for the selected product
            product_rules = rules_df[rules_df['antecedents_str'] == selected_product].sort_values(by='lift', ascending=False)
            
            if not product_rules.empty:
                st.write(f"🌟 **Sản phẩm thường được mua cùng** với **{selected_product}** (Customers also bought):")
                
                # Show recommendations in cards
                for idx, row in product_rules.head(5).iterrows():
                    consequent = row['consequents_str']
                    support = row['support']
                    confidence = row['confidence']
                    lift = row['lift']
                    
                    # Rationale & Business Strategy based on Lift & Confidence
                    if lift > 2.0:
                        strategy = "🎯 **Bundle Promotion**: Tặng mã giảm giá combo khi mua chung hai sản phẩm này."
                        merchandising = "🏪 **Trưng bày**: Đặt sản phẩm này ở kệ kế bên hoặc tại khu vực quầy thu ngân."
                    else:
                        strategy = "📈 **Cross-Selling**: Gợi ý mua kèm tại giỏ hàng online khi khách chuẩn bị thanh toán."
                        merchandising = "🏷️ **Email Marketing**: Gửi coupon ưu đãi riêng cho khách hàng đã mua sản phẩm."

                    st.markdown(f"""
                        <div class="rec-card">
                            <div class="rec-title">➕ Gợi ý mua kèm (Recommend): {consequent}</div>
                            <div style="margin-bottom: 8px;">
                                <span class="badge">Support: {support:.6f}</span>
                                <span class="badge">Confidence: {confidence:.2%}</span>
                                <span class="badge">Lift: {lift:.2f}x</span>
                            </div>
                            <div style="margin-top: 12px; font-size: 14px; color: #475569;">
                                <div>{strategy}</div>
                                <div style="margin-top: 4px;">{merchandising}</div>
                            </div>
                        </div>
                    """, unsafe_allow_html=True)
            else:
                st.info(f"Không có luật kết hợp mạnh nào chứa **{selected_product}**.")
                st.subheader("⭐ Alternative Best-Sellers (Popularity Fallback)")
                st.write("Gợi ý các mặt hàng bán chạy nhất cho khách hàng mới:")
                cols = st.columns(5)
                for i, prod in enumerate(popular_products[:5]):
                    cols[i].markdown(f"""
                        <div class="rec-card" style="text-align: center; padding: 15px;">
                            <div style="font-size: 28px;">📦</div>
                            <div style="font-weight: bold; font-size: 14px; margin-top: 8px;">{prod}</div>
                            <span class="badge" style="margin-top: 8px;">Top Popular</span>
                        </div>
                    """, unsafe_allow_html=True)
    else:
        st.warning("Không tìm thấy dữ liệu luật kết hợp. Vui lòng chạy notebook trước.")

# Tab 2: Rules Explorer Table
with tab2:
    st.subheader("🔍 Complete Association Rules Explorer")
    st.write("Browse, search, and sort the complete set of mined rules. Use the sidebar sliders to apply criteria thresholds.")

    if not filtered_rules.empty:
        # Search input
        search_query = st.text_input("🔍 Search product name in Rules:", "")
        
        display_df = filtered_rules.copy()
        if search_query:
            display_df = display_df[
                display_df['antecedents_str'].str.contains(search_query, case=False) |
                display_df['consequents_str'].str.contains(search_query, case=False)
            ]

        st.write(f"Displaying **{len(display_df)}** matching rules out of {len(rules_df)} total rules:")
        
        # Format table columns
        table_df = display_df[['antecedents_str', 'consequents_str', 'support', 'confidence', 'lift', 'leverage', 'conviction']].copy()
        table_df.columns = ['Product A (Antecedent)', 'Product B (Consequent)', 'Support', 'Confidence', 'Lift', 'Leverage', 'Conviction']
        
        # Display interactive dataframe
        st.dataframe(table_df.style.format({
            'Support': '{:.6f}',
            'Confidence': '{:.2%}',
            'Lift': '{:.2f}',
            'Leverage': '{:.6f}',
            'Conviction': '{:.2f}'
        }), use_container_width=True)
    else:
        st.info("No rules match the current sidebar filter criteria.")

# Tab 3: Visual Analytics
with tab3:
    st.subheader("📊 Association Rules Analytics Dashboard")

    if not rules_df.empty:
        # High level cards
        col1, col2, col3, col4 = st.columns(4)
        
        col1.markdown(f"""
            <div class="metric-card">
                <div class="metric-title">TOTAL RULES MINED</div>
                <div class="metric-value">{len(rules_df)}</div>
                <div class="metric-desc">At support >= 0.000015</div>
            </div>
        """, unsafe_allow_html=True)
        
        col2.markdown(f"""
            <div class="metric-card">
                <div class="metric-title">MAX LIFT</div>
                <div class="metric-value">{rules_df['lift'].max():.2f}x</div>
                <div class="metric-desc">Strongest relative link</div>
            </div>
        """, unsafe_allow_html=True)

        col3.markdown(f"""
            <div class="metric-card">
                <div class="metric-title">AVG CONFIDENCE</div>
                <div class="metric-value">{rules_df['confidence'].mean():.2%}</div>
                <div class="metric-desc">Average purchase likelihood</div>
            </div>
        """, unsafe_allow_html=True)

        col4.markdown(f"""
            <div class="metric-card">
                <div class="metric-title">UNIQUE PRODUCTS IN RULES</div>
                <div class="metric-value">{len(set(rules_df['antecedents_str']).union(set(rules_df['consequents_str'])))}</div>
                <div class="metric-desc">Out of 452 products</div>
            </div>
        """, unsafe_allow_html=True)

        st.markdown("---")

        # Top 10 Rules Plot
        st.subheader("🔥 Top 10 Strongest Product Pairings (by Lift)")
        top_10_lift = rules_df.sort_values(by='lift', ascending=False).head(10)
        
        # Plot using streamlit native bar chart
        chart_data = pd.DataFrame({
            'Lift': top_10_lift['lift'].values,
            'Product Combination': (top_10_lift['antecedents_str'] + " → " + top_10_lift['consequents_str']).values
        }).set_index('Product Combination')
        
        st.bar_chart(chart_data, color="#0f766e")
        
        # Scatter Plot Support vs Confidence
        st.subheader("📈 Rules Distribution (Support vs. Confidence)")
        
        scatter_df = rules_df.copy()
        scatter_df['Lift Category'] = pd.cut(scatter_df['lift'], bins=[1.0, 1.2, 1.5, 2.0, float('inf')], 
                                             labels=['Low (1.0-1.2)', 'Medium (1.2-1.5)', 'High (1.5-2.0)', 'Very High (2.0+)'])
        
        st.scatter_chart(
            scatter_df,
            x='support',
            y='confidence',
            color='Lift Category',
            size='lift'
        )
    else:
        st.warning("No analytics available. Rules data is missing.")
