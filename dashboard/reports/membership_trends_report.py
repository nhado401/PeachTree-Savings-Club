import streamlit as st
import urllib.parse
import random
import pandas as pd
from datetime import datetime, timedelta

def show_report(data, selected_year=None):
    """Main function to show the membership trends report"""
    try:
        # Check if we're showing city-level details
        if selected_year:
            show_city_level_details(selected_year)
        else:
            show_yearly_summary()
    except Exception as e:
        # If there's an error, clear parameters and show the yearly summary
        st.error("An error occurred. Returning to yearly summary...")
        st.query_params.clear()
        show_yearly_summary()

# Initialize session state variables
def init_session_state():
    if 'button_counter' not in st.session_state:
        st.session_state.button_counter = 0

def show_yearly_summary():
    """Display the yearly membership summary with links to drill down"""
    init_session_state()  # Ensure session state is initialized
    st.title("Membership Trends Report")
    
    # Generate mock yearly data
    current_year = datetime.now().year
    years_data = [
        {'year': year, 'total_memberships': random.randint(500, 2000)}
        for year in range(current_year, current_year - 5, -1)
    ]
    
    # Create DataFrame
    yearly_df = pd.DataFrame(years_data)
    
    # Display the data in a clean table with clickable years
    st.markdown("### Annual Membership Summary")
    st.markdown("Click on a year to view city-level data")
    
    # Add custom CSS for the table
    st.markdown("""
    <style>
    .header-row {
        font-weight: bold;
        border-bottom: 1px solid #ddd;
        padding-bottom: 5px;
        margin-bottom: 5px;
    }
    .data-row {
        padding: 8px 0;
        border-bottom: 1px solid #eee;
    }
    .data-row:hover {
        background-color: #f8f9fa;
    }
    .year-link {
        color: #1E88E5;
        text-decoration: none;
        cursor: pointer;
    }
    .year-link:hover {
        text-decoration: underline;
    }
    </style>
    <div class='header-row'>
        <div style='display: grid; grid-template-columns: 1fr 1fr 1fr;'>
            <div>Year</div>
            <div>Total Memberships</div>
            <div>Actions</div>
    </div>
    """, unsafe_allow_html=True)
    
    # Add data rows with clickable year links
    for _, row in yearly_df.iterrows():
            st.markdown(f"""
            <div class='data-row' style='display: grid; grid-template-columns: 1fr 1fr 1fr; align-items: center;'>
                <div>{int(row['year'])}</div>
                <div>{row['total_memberships']:,}</div>
                <div>
                    <a class='year-link' href='?membership_year={int(row['year'])}' style='color: #1E88E5; text-decoration: none;'>View Details</a>
                </div>
            </div>
            """, unsafe_allow_html=True)

def show_store_details(year, city_name, state):
    """Display store-level membership details for a specific city and year"""
    # Add a back button
    if st.button("← Back to City List", key=f"back_to_city_{city_name}_{state}"):
        # Clear city and state from query params to go back to city list
        params = dict(st.query_params)
        params.pop('city', None)
        params.pop('state', None)
        st.query_params.clear()
        st.query_params.update(params)
        st.rerun()
    
    st.title(f"Store Membership Report - {city_name}, {state} - {year}")
    
    try:
        # Generate mock store data for the selected city
        store_data = []
        num_stores = random.randint(3, 8)  # 3-8 stores per city
        
        for i in range(1, num_stores + 1):
            store_data.append({
                'storeNumber': i,
                'streetAddress': f"{random.randint(100, 9999)} {random.choice(['Main', 'Oak', 'Pine', 'Maple', 'Cedar'])} St.",
                'zipCode': f"{random.randint(10000, 99999)}",
                'cityName': city_name,
                'state': state,
                'total_membership_signups': random.randint(5, 150)
            })
        
        # Create DataFrame and sort by store number
        df = pd.DataFrame(store_data).sort_values('storeNumber')
        
        # Display the store details
        st.markdown(f"### Store Membership Details for {city_name}, {state}")
        
        # Format the DataFrame for display
        display_df = df[[
            'storeNumber', 'streetAddress', 'zipCode', 'total_membership_signups'
        ]].rename(columns={
            'storeNumber': 'Store #',
            'streetAddress': 'Address',
            'zipCode': 'ZIP Code',
            'total_membership_signups': 'Total Signups'
        })
        
        # Display the table
        st.dataframe(
            display_df,
            hide_index=True,
            use_container_width=True
        )
        
        # Add some summary metrics
        col1, col2, col3 = st.columns(3)
        with col1:
            st.metric("Total Stores", len(df))
        with col2:
            st.metric("Total Signups", df['total_membership_signups'].sum())
        with col3:
            avg_signups = df['total_membership_signups'].mean()
            st.metric("Avg. Signups per Store", f"{avg_signups:.1f}")
            
    except Exception as e:
        st.error(f"Error loading store details: {str(e)}")
        st.exception(e)

def show_city_level_details(year):
    """Display city-level membership details for a specific year"""
    # Add a back button to return to yearly summary
    if st.button("← Back to Yearly Summary", key=f"back_to_yearly_{year}"):
        # Clear all query params except membership_year
        params = dict(st.query_params)
        params = {k: v for k, v in params.items() if k == 'membership_year'}
        st.query_params.clear()
        st.query_params.update(params)
        st.rerun()
    
    # Check if we're showing store details
    if 'city' in st.query_params and 'state' in st.query_params:
        show_store_details(
            year=year,
            city_name=st.query_params['city'],
            state=st.query_params['state']
        )
        return
    
    st.title(f"Membership Report - {int(year)}")
    
    try:
        # Generate mock data for all possible cities
        all_cities = [
            'New York', 'Los Angeles', 'Chicago', 'Houston', 'Phoenix',
            'Philadelphia', 'San Antonio', 'San Diego', 'Dallas', 'San Jose',
            'Austin', 'Jacksonville', 'Fort Worth', 'Columbus', 'Charlotte',
            'San Francisco', 'Indianapolis', 'Seattle', 'Denver', 'Washington',
            'Boston', 'El Paso', 'Nashville', 'Detroit', 'Portland',
            'Oklahoma City', 'Las Vegas', 'Memphis', 'Louisville', 'Baltimore',
            'Milwaukee', 'Albuquerque', 'Tucson', 'Fresno', 'Sacramento',
            'Kansas City', 'Long Beach', 'Mesa', 'Atlanta', 'Colorado Springs',
            'Virginia Beach', 'Raleigh', 'Omaha', 'Miami', 'Oakland', 'Minneapolis',
            'Tulsa', 'Wichita', 'New Orleans', 'Arlington', 'Cleveland'
        ]

        all_states = [
            'NY', 'CA', 'IL', 'TX', 'AZ', 'PA', 'TX', 'CA', 'TX', 'CA',
            'TX', 'FL', 'TX', 'OH', 'NC', 'CA', 'IN', 'WA', 'CO', 'DC',
            'MA', 'TX', 'TN', 'MI', 'OR', 'OK', 'NV', 'TN', 'KY', 'MD',
            'WI', 'NM', 'AZ', 'CA', 'CA', 'MO', 'CA', 'AZ', 'GA', 'CO',
            'VA', 'NC', 'NE', 'FL', 'CA', 'MN', 'OK', 'KS', 'LA', 'TX', 'OH'
        ]

        # Generate mock data for all cities with more realistic distribution
        all_city_data = []
        for i in range(len(all_cities)):
            # Generate more signups for larger cities (first 25)
            if i < 25:
                total_signups = random.randint(50, 1000)
            else:
                total_signups = random.randint(5, 100)
                
            all_city_data.append({
                'city': f"{all_cities[i]} ({all_states[i]})",
                'total_signups': total_signups,
                'total_stores': random.randint(1, 5) if i >= 25 else random.randint(3, 15)
            })

        # Create DataFrame and sort by total_signups
        df = pd.DataFrame(all_city_data)
        
        # Top 25 cities by signups
        top_cities = df.sort_values('total_signups', ascending=False).head(25)
        
        # Bottom 25 cities by signups (with at least 1 signup for demonstration)
        bottom_cities = df[df['total_signups'] > 0].sort_values('total_signups').head(25)

        # Function to apply row styling for top cities (green highlight)
        def highlight_top(row):
            is_highlighted = row['Total Signups'] >= 250
            return ['background-color: #e6f7e6' if is_highlighted else ''] * len(row)
        
        # Function to apply row styling for bottom cities (red highlight)
        def highlight_bottom(row):
            is_highlighted = row['Total Signups'] <= 30
            return ['background-color: #ffebee' if is_highlighted else ''] * len(row)

        # Display the top 25 cities section
        st.markdown(f"### Top 25 Cities by Membership Signups - {int(year)}")
        
        # Create and display top cities table with clickable city names
        top_styled = top_cities.copy()
        
        # Create clickable city links
        def create_city_link(row):
            city, state = row['city'].split(' (')
            state = state.rstrip(')')
            return f'<a class="city-link" href="?membership_year={year}&city={city}&state={state}" target="_self">{row["city"]}</a>'
        
        top_styled['city_link'] = top_styled.apply(create_city_link, axis=1)
        
        # Display the table with clickable city names and highlighting
        st.markdown("""
        <style>
        .city-link {
            color: #1E88E5;
            text-decoration: none;
            cursor: pointer;
        }
        .city-link:hover {
            text-decoration: underline;
        }
        .highlight-green {
            background-color: #e6f7e6;
        }
        .highlight-red {
            background-color: #ffebee;
        }
        </style>
        """, unsafe_allow_html=True)
        
        # Display the table with clickable city names and highlighting
        st.markdown(
            "<div class='header-row' style='display: grid; grid-template-columns: 2fr 1fr 1fr; "
            "font-weight: bold; padding: 8px 0; border-bottom: 1px solid #ddd;'>"
            "<div>City (State)</div><div>Total Signups</div><div># of Stores</div></div>",
            unsafe_allow_html=True
        )
        
        for _, row in top_styled.iterrows():
            highlight_class = 'highlight-green' if row['total_signups'] >= 250 else ''
            st.markdown(f"""
            <div class='data-row {highlight_class}' style='display: grid; grid-template-columns: 2fr 1fr 1fr; align-items: center; padding: 8px 0; border-bottom: 1px solid #eee;'>
                <div>{row['city_link']}</div>
                <div>{row['total_signups']:,}</div>
                <div>{row['total_stores']}</div>
            </div>
            """, unsafe_allow_html=True)
        
        # Display the bottom 25 cities section
        st.markdown(f"### Bottom 25 Cities by Membership Signups - {int(year)}")
        st.caption("Cities with the fewest membership signups (minimum 1 signup)")
        
        # Create and display bottom cities table with clickable city names
        bottom_styled = bottom_cities.copy()
        
        # Create clickable city links for bottom cities
        def create_bottom_city_link(row):
            city, state = row['city'].split(' (')
            state = state.rstrip(')')
            return f'<a class="city-link" href="?membership_year={year}&city={city}&state={state}" target="_self">{row["city"]}</a>'
            
        bottom_styled['city_link'] = bottom_styled.apply(create_bottom_city_link, axis=1)
        
        # Display the table with clickable city names and highlighting
        st.markdown(
            "<div class='header-row' style='display: grid; grid-template-columns: 2fr 1fr 1fr; "
            "font-weight: bold; padding: 8px 0; border-bottom: 1px solid #ddd; margin-top: 20px;'>"
            "<div>City (State)</div><div>Total Signups</div><div># of Stores</div></div>",
            unsafe_allow_html=True
        )
        
        for _, row in bottom_styled.iterrows():
            highlight_class = 'highlight-red' if row['total_signups'] <= 30 else ''
            st.markdown(f"""
            <div class='data-row {highlight_class}' style='display: grid; grid-template-columns: 2fr 1fr 1fr; align-items: center; padding: 8px 0; border-bottom: 1px solid #eee;'>
                <div>{row['city_link']}</div>
                <div>{row['total_signups']:,}</div>
                <div>{row['total_stores']}</div>
            </div>
            """, unsafe_allow_html=True)

    except Exception as e:
        st.error(f"Error: {str(e)}")
        st.exception(e)