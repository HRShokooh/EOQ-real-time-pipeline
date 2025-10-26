from supabase import create_client, Client
import pandas as pd

# Replace with your actual Supabase project URL and anon key
url = "https://raqronyffihzqgoxsytz.supabase.co"
key = "eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJpc3MiOiJzdXBhYmFzZSIsInJlZiI6InJhcXJvbnlmZmloenFnb3hzeXR6Iiwicm9sZSI6ImFub24iLCJpYXQiOjE3NjE0NzgxNzcsImV4cCI6MjA3NzA1NDE3N30.pLxdAz6cT24sMX_HoIUTrHMDMcy-EiVZe5GB9Fx38K0"

# Create Supabase client
supabase: Client = create_client(url, key)

# Read data from 'products' table
products_response = supabase.table("products").select("*").execute()
products_data = products_response.data
products_df = pd.DataFrame(products_data)
print("Products Table:")
print(products_df.head())

# Read data from 'orders' table
orders_response = supabase.table("orders").select("*").execute()
orders_data = orders_response.data
orders_df = pd.DataFrame(orders_data)
print("Orders Table:")
print(orders_df.head())
