import sys
from pathlib import Path

# Ensure the src directory is on sys.path so local modules can be resolved by the editor and at runtime
sys.path.append(str(Path(__file__).resolve().parent))

import streamlit as st
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go

# Try the plain import first; if running as a package use a relative import as fallback
try:
    from data_handler import load_data, process_data
except Exception:
    from .data_handler import load_data, process_data

from eoq_calculator import calculate_eoq, calculate_reorder_point
from ml_model import InventoryPredictor

def create_order_history_chart(orders_df, product_id):
    """Create order history chart"""
    product_orders = orders_df[orders_df['productid'] == product_id]
    fig = px.line(
        product_orders, 
        x='orderdate', 
        y='quantity',
        title=f'Order History for Product {product_id}'
    )
    return fig

def create_category_distribution(products_df):
    """Create category distribution chart"""
    category_counts = products_df['category'].value_counts()
    fig = px.pie(
        values=category_counts.values,
        names=category_counts.index,
        title='Product Category Distribution'
    )
    return fig

def main():
    st.title("Inventory Management Dashboard")
    
    # Load data
    products_df, orders_df = load_data()
    analysis_df = process_data(products_df, orders_df)
    
    # Sidebar filters
    st.sidebar.header("Filters")
    selected_category = st.sidebar.selectbox(
        "Select Category",
        options=['All'] + list(products_df['category'].unique())
    )
    
    if selected_category != 'All':
        products_df = products_df[products_df['category'] == selected_category]
    
    selected_product = st.sidebar.selectbox(
        "Select Product",
        options=products_df['productid'].unique()
    )
    
    # Main content
    col1, col2 = st.columns([2, 1])
    
    with col1:
        st.subheader("Order History")
        order_history_chart = create_order_history_chart(orders_df, selected_product)
        st.plotly_chart(order_history_chart)
    
    with col2:
        st.subheader("Product Information")
        product_info = products_df[products_df['productid'] == selected_product].iloc[0]
        st.write(f"Product ID: {product_info['productid']}")
        st.write(f"Product Name: {product_info['productname']}")
        st.write(f"Category: {product_info['category']}")
        st.write(f"Unit Price: ${product_info['unitprice']:.2f}")
    
    # Category Distribution
    st.subheader("Category Distribution")
    category_chart = create_category_distribution(products_df)
    st.plotly_chart(category_chart)
    
    # ML Model Training and Predictions
    if st.button("Train Model and Update Predictions"):
        with st.spinner("Training model and generating predictions..."):
            predictor = InventoryPredictor()
            model = predictor.train(orders_df)
            
            # Make predictions for the selected product
            product_orders = orders_df[orders_df['productid'] == selected_product]
            features = predictor.prepare_features(product_orders)
            predictions = predictor.predict(features)
            
            # Display predictions
            st.subheader("Demand Predictions")
            predictions_df = pd.DataFrame({
                'Date': product_orders['orderdate'],
                'Actual': product_orders['quantity'],
                'Predicted': predictions
            })
            
            fig = go.Figure()
            fig.add_trace(go.Scatter(
                x=predictions_df['Date'],
                y=predictions_df['Actual'],
                name='Actual'
            ))
            fig.add_trace(go.Scatter(
                x=predictions_df['Date'],
                y=predictions_df['Predicted'],
                name='Predicted'
            ))
            fig.update_layout(title='Actual vs Predicted Demand')
            st.plotly_chart(fig)

if __name__ == "__main__":
    main()