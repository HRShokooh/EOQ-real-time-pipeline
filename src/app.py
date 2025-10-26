import streamlit as st
import pandas as pd
import plotly.express as px
from data_loader import load_data, update_predictions
from eoq_calculator import calculate_eoq, calculate_reorder_point
from ml_model import DemandPredictor

def main():
    st.title("Inventory Management Dashboard")
    
    # Load data
    products_df, orders_df = load_data()
    
    # Initialize and train ML model
    predictor = DemandPredictor()
    model = predictor.train(orders_df)
    
    # Sidebar for filters
    st.sidebar.header("Filters")
    selected_product = st.sidebar.selectbox(
        "Select Product",
        options=products_df['ProductID'].unique()
    )
    
    # Main content
    col1, col2 = st.columns(2)
    
    with col1:
        st.subheader("Product Information")
        product_info = products_df[products_df['ProductID'] == selected_product].iloc[0]
        st.write(f"Product ID: {product_info['ProductID']}")
        st.write(f"Unit Price: ${product_info['UnitPrice']:.2f}")
        
        # Calculate and display EOQ
        annual_demand = orders_df[orders_df['ProductID'] == selected_product]['Quantity'].sum()
        eoq = calculate_eoq(annual_demand, product_info['UnitPrice'])
        st.write(f"Economic Order Quantity (EOQ): {eoq:.0f} units")
        
        # Calculate and display Reorder Point
        daily_demand = annual_demand / 365
        safety_stock = daily_demand * 7  # 1 week safety stock
        reorder_point = calculate_reorder_point(daily_demand, 7, safety_stock)
        st.write(f"Reorder Point: {reorder_point:.0f} units")
    
    with col2:
        st.subheader("Order History")
        product_orders = orders_df[orders_df['ProductID'] == selected_product]
        fig = px.line(product_orders, x='OrderDate', y='Quantity', 
                     title='Order History Over Time')
        st.plotly_chart(fig)
    
    # Update predictions in Supabase
    if st.button("Update Predictions"):
        update_predictions(selected_product, eoq, reorder_point)
        st.success("Predictions updated successfully!")

if __name__ == "__main__":
    main()