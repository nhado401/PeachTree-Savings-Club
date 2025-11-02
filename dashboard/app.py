import streamlit as st
import pandas as pd
import plotly.express as px
from datetime import datetime, timedelta
import random
import os
import sys

# Add the reports directory to the path
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

# Page config
st.set_page_config(
    page_title="Peachtree Savings Club Dashboard",
    page_icon="📊",
    layout="wide"
)

def generate_mock_data():
    """
    Generate mock data for the dashboard
    Returns:
        dict: Dictionary containing stores, products, and sales data
    """
    # Generate mock stores
    stores = [
        {'store_id': i+1, 'name': f'Store {i+1}', 'city': random.choice(['Atlanta', 'Savannah', 'Augusta', 'Macon', 'Athens']), 
         'state': 'GA', 'phone': f'404-{random.randint(100,999)}-{random.randint(1000,9999)}'}
        for i in range(10)
    ]
    
    # Generate mock products
    categories = ['Electronics', 'Groceries', 'Home', 'Clothing', 'Sports']
    products = [
        {
            'product_id': i+1,
            'name': f'Product {i+1}',
            'category': random.choice(categories),
            'price': round(random.uniform(10, 500), 2),
            'manufacturer': f'Manufacturer {random.randint(1, 5)}'
        }
        for i in range(50)
    ]
    
    # Generate mock sales data
    sales = []
    for _ in range(1000):
        product = random.choice(products)
        store = random.choice(stores)
        sale_date = datetime.now() - timedelta(days=random.randint(1, 365))
        quantity = random.randint(1, 5)
        discount = min(random.uniform(0, 0.3), 0.3)  # Max 30% discount
        
        sales.append({
            'sale_id': len(sales) + 1,
            'product_id': product['product_id'],
            'store_id': store['store_id'],
            'sale_date': sale_date,
            'quantity': quantity,
            'price': product['price'],
            'discount': discount,
            'total': product['price'] * quantity * (1 - discount),
            'customer_id': random.randint(1, 200)  # Mock customer IDs
        })
    
    # Create DataFrames
    sales_df = pd.DataFrame(sales)
    
    return {
        'products': pd.DataFrame(products),
        'sales': sales_df
    }

# Initialize session state for data
if 'data' not in st.session_state:
    st.session_state.data = generate_mock_data()

# Import the revenue population report
from reports.revenue_population_report import show_report as show_revenue_population_report

# Define report options
report_options = [
    "Manufacturer Report", 
    "Category Report", 
    "Speaker Revenue Analysis",
    "Store Revenue by State and Year",
    "AC Sales on Groundhog Day",
    "Revenue by Population",
    "Membership trends"
]

# Initialize report type in session state if not exists
if 'report_type' not in st.session_state:
    st.session_state.report_type = report_options[0]  # Default to first option

# Check for membership report with year parameter first
if 'membership_year' in st.query_params:
    st.session_state.report_type = "Membership trends"
    st.session_state.membership_year = st.query_params['membership_year']

# Store the current report type to detect changes
previous_report = st.session_state.get('report_type', None)

# Report selection
report_type = st.sidebar.radio(
    "Select Report",
    report_options,
    index=report_options.index(st.session_state.report_type)  # Set the active selection
)

# Update session state when report changes
if 'previous_report' not in st.session_state:
    st.session_state.previous_report = report_type

# Clear parameters when switching reports
if st.session_state.previous_report != report_type:
    st.query_params.clear()
    st.session_state.previous_report = report_type

# Render the selected report
if report_type == "Manufacturer Report":
    from reports.manufacturer_report import show_report
    show_report(st.session_state.data)
elif report_type == "Category Report":
    from reports.category_report import show_report
    show_report(st.session_state.data)
elif report_type == "Speaker Revenue Analysis":
    from reports.speaker_revenue_report import show_report
    show_report(st.session_state.data)
elif report_type == "Store Revenue by State and Year":
    from reports.store_revenue_by_state_year import show_report
    show_report(st.session_state.data)
elif report_type == "AC Sales on Groundhog Day":
    from reports.ac_sales_report import show_report
    show_report(st.session_state.data)
elif report_type == "State with Highest Volume for Each Category":
    from reports.state_volume_report import show_report
    show_report(st.session_state.data)
elif report_type == "Revenue by Population":
    show_revenue_population_report(st.session_state.data)
elif report_type == "Membership trends":
    from reports.membership_trends_report import show_report
    if 'membership_year' in st.query_params:
        show_report(st.session_state.data, st.query_params['membership_year'])
    else:
        show_report(st.session_state.data, None)
# Add some custom CSS
st.markdown("""
<style>
    .main .block-container {
        padding-top: 2rem;
{{ ... }}
    }
    .stButton>button {
        width: 100%;
    }
    .stSelectbox, .stSlider, .stTextInput {
        margin-bottom: 1rem;
    }
</style>
""", unsafe_allow_html=True)
