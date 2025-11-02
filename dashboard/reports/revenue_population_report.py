import streamlit as st
import pandas as pd
from datetime import datetime

def get_mock_revenue_data():
    """
    Generate mock revenue data by population category based on the SQL query structure
    """
    # Mock data for the report
    data = [
        {
            'year': 2023,
            'state': 'NY',
            'city': 'New York',
            'population': 8804190,
            'total_revenue': 1850000.00,
            'revenue_per_capita': 210.14,
            'population_category': 'Extra Large (9M+)'
        },
        {
            'year': 2023,
            'state': 'CA',
            'city': 'Los Angeles',
            'population': 3898747,
            'total_revenue': 920000.00,
            'revenue_per_capita': 235.94,
            'population_category': 'Medium (3.7M-6.7M)'
        },
        {
            'year': 2023,
            'state': 'IL',
            'city': 'Chicago',
            'population': 2746388,
            'total_revenue': 650000.00,
            'revenue_per_capita': 236.68,
            'population_category': 'Small (<3.7M)'
        },
        {
            'year': 2023,
            'state': 'TX',
            'city': 'Houston',
            'population': 2304580,
            'total_revenue': 540000.00,
            'revenue_per_capita': 234.37,
            'population_category': 'Small (<3.7M)'
        },
        {
            'year': 2023,
            'state': 'AZ',
            'city': 'Phoenix',
            'population': 1608139,
            'total_revenue': 380000.00,
            'revenue_per_capita': 236.30,
            'population_category': 'Small (<3.7M)'
        },
        {
            'year': 2022,
            'state': 'NY',
            'city': 'New York',
            'population': 8804190,
            'total_revenue': 1750000.00,
            'revenue_per_capita': 198.77,
            'population_category': 'Extra Large (9M+)'
        },
        {
            'year': 2022,
            'state': 'CA',
            'city': 'Los Angeles',
            'population': 3898747,
            'total_revenue': 850000.00,
            'revenue_per_capita': 218.02,
            'population_category': 'Medium (3.7M-6.7M)'
        },
        {
            'year': 2022,
            'state': 'IL',
            'city': 'Chicago',
            'population': 2746388,
            'total_revenue': 600000.00,
            'revenue_per_capita': 218.47,
            'population_category': 'Small (<3.7M)'
        }
    ]
    
    return pd.DataFrame(data)

def show_report(data):
    st.title("📊 Revenue by Population")
    
    # Get mock data
    df = get_mock_revenue_data()
    
    # Pivot the data for better display
    pivot_df = df.pivot_table(
        index='year',
        columns='population_category',
        values='total_revenue',
        aggfunc='sum',
        fill_value=0
    ).reset_index()
    
    # Reorder columns to match the desired format
    column_order = ['year'] + [
        'Small (<3.7M)',
        'Medium (3.7M-6.7M)',
        'Large (6.7M-9M)',
        'Extra Large (9M+)'
    ]
    
    # Ensure all columns exist in the pivot table
    for col in column_order[1:]:
        if col not in pivot_df.columns:
            pivot_df[col] = 0
    
    # Select and reorder columns
    pivot_df = pivot_df[column_order]
    
    # Rename year column to match the desired output
    pivot_df = pivot_df.rename(columns={'year': 'Year'})
    
    # Format currency columns
    for col in pivot_df.columns[1:]:  # Skip the Year column
        pivot_df[col] = pivot_df[col].apply(lambda x: f"${x:,.2f}")
    
    # Display the data table
    st.dataframe(pivot_df, hide_index=True, use_container_width=True)
    
    # Add a note that this is mock data
    st.caption("Note: This report is currently showing mock data. Connect to the database to view real data.")
