import streamlit as st
import pandas as pd
import numpy as np
from datetime import datetime

def generate_mock_data(year, quarter):
    """Generate realistic mock data for state volume by category"""
    # Categories for demonstration
    categories = [
        'Air Conditioner', 'Refrigerator', 'Washing Machine',
        'Television', 'Microwave', 'Vacuum Cleaner'
    ]
    
    # State preferences by category (for more realistic distribution)
    state_preferences = {
        'Air Conditioner': ['TX', 'FL', 'AZ', 'CA', 'GA'],
        'Refrigerator': ['CA', 'TX', 'FL', 'NY', 'PA'],
        'Washing Machine': ['TX', 'CA', 'FL', 'NY', 'IL'],
        'Television': ['CA', 'NY', 'TX', 'FL', 'IL'],
        'Microwave': ['TX', 'CA', 'FL', 'NY', 'PA'],
        'Vacuum Cleaner': ['CA', 'TX', 'FL', 'NY', 'IL']
    }
    
    # Base sales volume by category and quarter
    base_volumes = {
        'Air Conditioner': [800, 1200, 1500, 1000],  # Q1 to Q4
        'Refrigerator': [900, 1000, 1100, 950],
        'Washing Machine': [1000, 1100, 1200, 1050],
        'Television': [1500, 1800, 2000, 2200],  # Higher in Q4 for holidays
        'Microwave': [1200, 1100, 1000, 1300],
        'Vacuum Cleaner': [1000, 950, 900, 1200]  # Higher in Q4 for holidays
    }
    
    # Generate mock data
    mock_data = []
    
    for category in categories:
        # Get preferred states for this category
        preferred_states = state_preferences[category]
        
        # 70% chance to pick from preferred states, 30% from others
        if np.random.random() < 0.7:
            state = np.random.choice(preferred_states)
        else:
            # Pick from non-preferred states
            other_states = [s for s in ['AL', 'AK', 'AZ', 'AR', 'CA', 'CO', 'CT', 'DE', 'FL', 'GA',
                                      'HI', 'ID', 'IL', 'IN', 'IA', 'KS', 'KY', 'LA', 'ME', 'MD',
                                      'MA', 'MI', 'MN', 'MS', 'MO', 'MT', 'NE', 'NV', 'NH', 'NJ',
                                      'NM', 'NY', 'NC', 'ND', 'OH', 'OK', 'OR', 'PA', 'RI', 'SC',
                                      'SD', 'TN', 'TX', 'UT', 'VT', 'VA', 'WA', 'WV', 'WI', 'WY']
                          if s not in preferred_states]
            state = np.random.choice(other_states)
        
        # Get base volume for this category and quarter
        base_volume = base_volumes[category][quarter - 1]
        
        # Add some randomness (5% up or down)
        volume = int(base_volume * np.random.uniform(0.95, 1.05))
        
        mock_data.append({
            'categoryName': category,
            'state': state,
            'total_sale': volume
        })
    
    return pd.DataFrame(mock_data).sort_values('categoryName')

def get_available_years_quarters(data):
    """Get available years and quarters from the data"""
    # In a real implementation, this would query the database
    # For now, return a fixed range
    current_year = datetime.now().year
    years = list(range(2020, current_year + 1))
    quarters = [1, 2, 3, 4]
    return years, quarters

def show_report(data):
    st.title("📊 State with Highest Volume for Each Category")
    
    # Show mock data warning
    #st.warning("⚠️ Displaying mock data for demonstration purposes")
    
    # Get available years and quarters
    years, _ = get_available_years_quarters(data)
    quarters = ["Q1 (Jan-Mar)", "Q2 (Apr-Jun)", "Q3 (Jul-Sep)", "Q4 (Oct-Dec)"]
    
    # Create selection widgets in columns
    col1, col2 = st.columns(2)
    with col1:
        selected_year = st.selectbox("Select Year", years, index=len(years)-1)
    with col2:
        selected_quarter = st.selectbox("Select Quarter", quarters)
    
    # Convert quarter selection to number (1-4)
    quarter_num = quarters.index(selected_quarter) + 1
    
    # Generate and display the data
    result_df = generate_mock_data(selected_year, quarter_num)
    
    # Display the results in a clean table
    st.dataframe(
        result_df,
        column_config={
            'categoryName': 'Category',
            'state': 'State with Highest Volume',
            'total_sale': st.column_config.NumberColumn('Total Units Sold', format='%d')
        },
        hide_index=True,
        use_container_width=True,
        height=(len(result_df) + 1) * 35 + 3  # Dynamic height based on rows
    )
    
    # Show the selected period as a caption
    st.caption(f"Data shown for {selected_quarter} {selected_year}")

# This allows the file to be run directly for testing
if __name__ == "__main__":
    show_report({})
