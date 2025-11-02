import streamlit as st
import pandas as pd
from datetime import datetime

def show_report(data):
    st.title("Store Revenue by State and Year")
    st.write("This report shows revenue by store, broken down by year and state.")
    
    # Mock data - in a real app, this would come from the database
    mock_stores = [
        {
            'store_id': 1,
            'store_address': '123 Main St',
            'store_zip': '10001',
            'city': 'New York',
            'state': 'NY',
            'year': 2023,
            'total_revenue': 1250000.00,
            'retail_revenue': 850000.00,
            'discounted_revenue': 400000.00
        },
        {
            'store_id': 2,
            'store_address': '456 Broadway',
            'store_zip': '10002',
            'city': 'New York',
            'state': 'NY',
            'year': 2023,
            'total_revenue': 980000.00,
            'retail_revenue': 750000.00,
            'discounted_revenue': 230000.00
        },
        {
            'store_id': 3,
            'store_address': '789 5th Ave',
            'store_zip': '10022',
            'city': 'New York',
            'state': 'NY',
            'year': 2022,
            'total_revenue': 1500000.00,
            'retail_revenue': 1100000.00,
            'discounted_revenue': 400000.00
        },
        {
            'store_id': 4,
            'store_address': '101 Market St',
            'store_zip': '19103',
            'city': 'Philadelphia',
            'state': 'PA',
            'year': 2023,
            'total_revenue': 920000.00,
            'retail_revenue': 650000.00,
            'discounted_revenue': 270000.00
        }
    ]
    
    # Create DataFrame from mock data
    df = pd.DataFrame(mock_stores)
    
    # State selection
    states = sorted(df['state'].unique())
    selected_state = st.selectbox("Select State", states)
    
    # Filter data by selected state
    filtered_df = df[df['state'] == selected_state].copy()
    
    if filtered_df.empty:
        st.warning("No data available for the selected state.")
        return
    
    # Sort by year (descending) and then by total_revenue (descending)
    filtered_df = filtered_df.sort_values(by=['year', 'total_revenue'], ascending=[False, False])
    
    # Display summary metrics
    st.subheader(f"Revenue Summary for {selected_state}")
    
    # Calculate metrics for the selected state
    total_stores = filtered_df['store_id'].nunique()
    total_revenue = filtered_df['total_revenue'].sum()
    
    col1, col2, col3 = st.columns(3)
    with col1:
        st.metric("Total Stores", total_stores)
    with col2:
        st.metric("Total Revenue", f"${total_revenue:,.2f}")
    with col3:
        years = ", ".join(map(str, sorted(filtered_df['year'].unique(), reverse=True)))
        st.metric("Years Available", years)
    
    # Display the detailed table
    st.subheader("Store Revenue Details")
    
    # Format the display DataFrame
    display_df = filtered_df.rename(columns={
        'store_id': 'Store ID',
        'store_address': 'Address',
        'store_zip': 'ZIP Code',
        'city': 'City',
        'year': 'Year',
        'total_revenue': 'Total Revenue',
        'retail_revenue': 'Retail Revenue',
        'discounted_revenue': 'Discounted Revenue'
    })
    
    # Configure column display
    st.dataframe(
        display_df[[
            'Year', 'Store ID', 'Address', 'City', 'ZIP Code',
            'Total Revenue', 'Retail Revenue', 'Discounted Revenue'
        ]],
        column_config={
            'Year': st.column_config.NumberColumn(format="%d"),
            'Store ID': st.column_config.NumberColumn(format="%d"),
            'ZIP Code': st.column_config.TextColumn(),
            'Total Revenue': st.column_config.NumberColumn(
                format="$%,.2f"
            ),
            'Retail Revenue': st.column_config.NumberColumn(
                format="$%,.2f"
            ),
            'Discounted Revenue': st.column_config.NumberColumn(
                format="$%,.2f"
            )
        },
        hide_index=True,
        use_container_width=True
    )
    
    # Add a note about mock data
    st.caption("Note: This report is currently showing mock data. Connect to the database to view real data.")
    
    # In a real implementation, you would use a query like this:
    """
    WITH store_revenue AS (
        SELECT 
            s.store_id,
            s.store_address,
            s.store_zip,
            s.city,
            s.state,
            YEAR(ps.sale_date) AS year,
            SUM(ps.sale_quantity * ps.sale_price) AS total_revenue,
            SUM(CASE 
                WHEN pd.discount_id IS NULL THEN ps.sale_quantity * ps.sale_price 
                ELSE 0 
            END) AS retail_revenue,
            SUM(CASE 
                WHEN pd.discount_id IS NOT NULL THEN ps.sale_quantity * (ps.sale_price - pd.discount_amount)
                ELSE 0 
            END) AS discounted_revenue
        FROM Store s
        JOIN ProductSale ps ON s.store_id = ps.store_id
        LEFT JOIN ProductDiscount pd ON ps.product_id = pd.product_id 
            AND ps.sale_date = pd.discount_date
        GROUP BY s.store_id, s.store_address, s.store_zip, s.city, s.state, YEAR(ps.sale_date)
    )
    SELECT * FROM store_revenue
    WHERE state = %(selected_state)s
    ORDER BY year DESC, total_revenue DESC;
    """
    
    # Example of how to use the query with parameters:
    # results = execute_query(query, {'selected_state': selected_state})
    # df = pd.DataFrame(results)
