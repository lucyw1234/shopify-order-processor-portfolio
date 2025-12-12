import pandas as pd
import matplotlib.pyplot as plt
import os

# --- CONFIGURATION ---
FILE_PATH = 'orders.csv'  # Ensure this matches your file name
OUTPUT_IMAGE = 'revenue_dashboard.png'

def load_and_clean_data(csv_file):
    """
    Reads the CSV and fixes the currency formatting.
    """
    print(f"📂 Loading data from {csv_file}...")
    
    try:
        df = pd.read_csv(csv_file)
        
        # 1. Clean the 'Total Amount' column (Remove '$' and ',')
        # We assume column name is 'Total Amount' based on your headers
        df['Total Amount'] = df['Total Amount'].astype(str).str.replace('$', '').str.replace(',', '')
        df['Total Amount'] = pd.to_numeric(df['Total Amount'])
        
        # 2. Convert 'Order Date' to datetime objects
        df['Order Date'] = pd.to_datetime(df['Order Date'])
        
        print("✅ Data cleaned successfully!")
        return df
    except FileNotFoundError:
        print("❌ Error: 'orders.csv' not found. Please export your Google Sheet to this folder.")
        return None

def analyze_performance(df):
    """
    Calculates total stats and flags high-value orders.
    """
    print("\n--- 📊 WEEKLY PERFORMANCE REPORT ---")
    
    # Total Revenue
    total_revenue = df['Total Amount'].sum()
    print(f"💰 Total Revenue: ${total_revenue:,.2f}")
    
    # Average Order Value
    aov = df['Total Amount'].mean()
    print(f"📉 Average Order Value: ${aov:,.2f}")
    
    # Flag Unusual Orders (High Value > $100)
    high_value_orders = df[df['Total Amount'] > 100]
    if not high_value_orders.empty:
        print(f"\n🚨 ALERT: {len(high_value_orders)} High-Value Orders Detected:")
        print(high_value_orders[['Order ID', 'Total Amount', 'Customer Name']].to_string(index=False))
    else:
        print("\n✅ No unusual order patterns detected.")

def create_dashboard(df):
    """
    Creates a visual chart of revenue over time.
    """
    print("\n🎨 Generating Dashboard...")
    
    # Group by Date to get daily totals
    daily_revenue = df.groupby(df['Order Date'].dt.date)['Total Amount'].sum()
    
    # Plotting
    plt.figure(figsize=(10, 6))
    daily_revenue.plot(kind='bar', color='#90EE90', edgecolor='black')
    
    plt.title('Daily Revenue Tracker', fontsize=16, fontweight='bold')
    plt.xlabel('Date', fontsize=12)
    plt.ylabel('Revenue ($)', fontsize=12)
    plt.grid(axis='y', linestyle='--', alpha=0.7)
    plt.tight_layout()
    
    # Save the chart
    plt.savefig(OUTPUT_IMAGE)
    print(f"🖼️ Dashboard saved as '{OUTPUT_IMAGE}'")

# --- MAIN EXECUTION ---
if __name__ == "__main__":
    if os.path.exists(FILE_PATH):
        df = load_and_clean_data(FILE_PATH)
        if df is not None:
            analyze_performance(df)
            create_dashboard(df)
    else:
        print("⚠️ Waiting for data... (Please save 'orders.csv' in this folder)")