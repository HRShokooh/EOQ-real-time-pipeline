import pandas as pd
from supabase import create_client
from config import SUPABASE_URL, SUPABASE_KEY

def init_supabase():
    return create_client(SUPABASE_URL, SUPABASE_KEY)

def load_data():
    """Load data from Supabase tables"""
    supabase = init_supabase()
    
    # Fetch data from products table
    products = supabase.table('products').select("*").execute()
    products_df = pd.DataFrame(products.data)
    
    # Fetch data from orders table
    orders = supabase.table('orders').select("*").execute()
    orders_df = pd.DataFrame(orders.data)
    
    return products_df, orders_df

def update_predictions(product_id, eoq, reorder_point):
    """Update predictions in Supabase"""
    supabase = init_supabase()
    supabase.table('products').update({
        'eoq': eoq,
        'reorder_point': reorder_point
    }).eq('ProductID', product_id).execute()