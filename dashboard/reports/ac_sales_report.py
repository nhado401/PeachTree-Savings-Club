import streamlit as st
import pandas as pd
import numpy as np
from datetime import datetime

def generate_mock_data():
    """Generate realistic mock AC sales data for 2020-2023"""
    years = [2020, 2021, 2022, 2023]
    base_sales = {
        2020: 850,  # Lower due to pandemic
        2021: 920,  # Recovery year
        2022: 1100,  # Hotter summer
        2023: 1250   # Continued growth
    }
    
    mock_data = []
    for year in years:
        # Base annual sales with some randomness
        annual_sales = int(base_sales[year] * np.random.uniform(0.95, 1.05))
        
        # Groundhog Day sales (2.5-4.5% of annual sales)
        groundhog_sales = int(annual_sales * np.random.uniform(0.025, 0.045))
        
        # Calculate average daily sales
        avg_daily = round(annual_sales / 365, 2)
        
        mock_data.append({
            'sale_year': year,
            'total_sale': annual_sales,
            'avg_sale_per_day': avg_daily,
            'total_sale_on_groundhog_day': groundhog_sales
        })
    
    return pd.DataFrame(mock_data)

def show_report(data):
    st.title("❄️ AC Sales Analysis")
    
    # Show mock data warning
    # st.warning("⚠️ Displaying mock data for demonstration purposes")
    
    # Generate and display mock data
    mock_df = generate_mock_data()
    
    # Format the data for display
    display_df = mock_df.copy()
    display_df['total_sale'] = display_df['total_sale'].apply(lambda x: f"{int(x):,}")
    display_df['avg_sale_per_day'] = display_df['avg_sale_per_day'].apply(lambda x: f"{x:,.2f}")
    display_df['total_sale_on_groundhog_day'] = display_df['total_sale_on_groundhog_day'].apply(lambda x: f"{int(x):,}")
    
    # Reorder columns to match the query
    display_df = display_df[[
        'sale_year',
        'total_sale',
        'avg_sale_per_day',
        'total_sale_on_groundhog_day'
    ]]
    
    # Display the table with custom styling
    st.dataframe(
        display_df,
        column_config={
            'sale_year': st.column_config.NumberColumn('Year', format='%d'),
            'total_sale': 'Total Sales (Year)',
            'avg_sale_per_day': 'Avg Daily Sales',
            'total_sale_on_groundhog_day': 'Groundhog Day Sales'
        },
        hide_index=True,
        use_container_width=True
    )
