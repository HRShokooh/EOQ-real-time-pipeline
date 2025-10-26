from pathlib import Path
import pandas as pd
import numpy as np
from supabase import create_client
from dotenv import load_dotenv
import os

# Load environment variables
load_dotenv()

# Initialize Supabase client
supabase = create_client(
    os.getenv('SUPABASE_URL'),
    os.getenv('SUPABASE_KEY')
)

def load_data():
    """Load data from CSV files"""
    current_dir = Path(__file__).parent
    products_df = pd.read_csv(current_dir / "data/products.csv")
    orders_df = pd.read_csv(current_dir / "data/orders.csv")
    
    # Convert dates to datetime
    orders_df['orderdate'] = pd.to_datetime(orders_df['orderdate'])
    
    return products_df, orders_df

def update_predictions_in_supabase(predictions_df):
    """Update predictions in Supabase"""
    # Convert predictions to records
    records = predictions_df.to_dict('records')
    
    # Update each record in Supabase
    for record in records:
        supabase.table('product_predictions').upsert({
            'productid': record['productid'],
            'predicted_demand': record['predicted_demand'],
            'eoq': record['eoq'],
            'reorder_point': record['reorder_point'],
            'last_updated': pd.Timestamp.now().isoformat()
        }).execute()
    
    print("Predictions updated in Supabase")

def process_data(products_df, orders_df):
    """Process and combine data for analysis"""
    # Calculate annual demand per product
    annual_demand = orders_df.groupby('productid').agg({
        'quantity': 'sum',
        'orderid': 'count'
    }).rename(columns={'orderid': 'number_of_orders'})
    
    # Merge with products
    analysis_df = annual_demand.merge(
        products_df[['productid', 'unitprice', 'category']], 
        on='productid', 
        how='left'
    )
    
    return analysis_df

def save_predictions(predictions_df, output_path):
    """Save predictions to CSV"""
    predictions_df.to_csv(output_path, index=False)
    print(f"Predictions saved to {output_path}")