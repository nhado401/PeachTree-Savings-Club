import streamlit as st
import pandas as pd
from typing import Dict, List, Any

def get_mock_manufacturer_data() -> pd.DataFrame:
    """
    Generate mock manufacturer data that matches the SQL query structure
    """
    mock_data = [
        {
            'manufacturerID': 'M001',
            'manufacturerName': 'TechMaster',
            'totalProducts': 15,
            'averageRetailPrice': 1299.99,
            'minimumRetailPrice': 499.99,
            'maximumRetailPrice': 2499.99,
            'retailPriceRange': 2000.00,
            'maxDiscount': 0.25  # 25% max discount
        },
        {
            'manufacturerID': 'M002',
            'manufacturerName': 'HomeComfort',
            'totalProducts': 22,
            'averageRetailPrice': 899.50,
            'minimumRetailPrice': 199.99,
            'maximumRetailPrice': 1899.99,
            'retailPriceRange': 1700.00,
            'maxDiscount': 0.20  # 20% max discount
        },
        {
            'manufacturerID': 'M003',
            'manufacturerName': 'EcoLiving',
            'totalProducts': 18,
            'averageRetailPrice': 749.99,
            'minimumRetailPrice': 99.99,
            'maximumRetailPrice': 1599.99,
            'retailPriceRange': 1500.00,
            'maxDiscount': 0.15  # 15% max discount
        },
        {
            'manufacturerID': 'M004',
            'manufacturerName': 'PowerPlus',
            'totalProducts': 12,
            'averageRetailPrice': 649.99,
            'minimumRetailPrice': 149.99,
            'maximumRetailPrice': 1299.99,
            'retailPriceRange': 1150.00,
            'maxDiscount': 0.30  # 30% max discount
        },
        {
            'manufacturerID': 'M005',
            'manufacturerName': 'UrbanStyle',
            'totalProducts': 25,
            'averageRetailPrice': 549.50,
            'minimumRetailPrice': 79.99,
            'maximumRetailPrice': 999.99,
            'retailPriceRange': 920.00,
            'maxDiscount': 0.10  # 10% max discount
        }
    ]
    
    # Convert to DataFrame and sort by averageRetailPrice in descending order
    df = pd.DataFrame(mock_data)
    return df.sort_values('averageRetailPrice', ascending=False)

def get_mock_products(manufacturer_id: str) -> List[Dict[str, Any]]:
    """
    Generate mock product data for a given manufacturer
    """
    # Base product templates for different manufacturers
    product_templates = {
        'M001': [
            {'id': 'P001', 'name': '4K Smart TV 65\"', 'price': 1999.99, 'categories': ['Electronics', 'TV']},
            {'id': 'P002', 'name': 'Gaming Laptop Pro', 'price': 2499.99, 'categories': ['Electronics', 'Computers']},
            {'id': 'P003', 'name': 'Wireless Earbuds', 'price': 199.99, 'categories': ['Electronics', 'Audio']},
            {'id': 'P004', 'name': 'Smartphone X', 'price': 1199.99, 'categories': ['Electronics', 'Phones']},
            {'id': 'P005', 'name': 'Smart Watch 3', 'price': 499.99, 'categories': ['Electronics', 'Wearables']}
        ],
        'M002': [
            {'id': 'P101', 'name': 'King Size Bed', 'price': 1899.99, 'categories': ['Furniture', 'Bedroom']},
            {'id': 'P102', 'name': 'Leather Sofa', 'price': 1599.99, 'categories': ['Furniture', 'Living Room']},
            {'id': 'P103', 'name': 'Dining Table Set', 'price': 899.99, 'categories': ['Furniture', 'Dining']},
            {'id': 'P104', 'name': 'Office Chair', 'price': 299.99, 'categories': ['Furniture', 'Office']},
            {'id': 'P105', 'name': 'Coffee Table', 'price': 199.99, 'categories': ['Furniture', 'Living Room']}
        ],
        'M003': [
            {'id': 'P201', 'name': 'Solar Panel Kit', 'price': 1599.99, 'categories': ['Home Improvement', 'Energy']},
            {'id': 'P202', 'name': 'Compost Bin', 'price': 99.99, 'categories': ['Garden', 'Composting']},
            {'id': 'P203', 'name': 'Bamboo Bedding Set', 'price': 199.99, 'categories': ['Bedding', 'Eco-Friendly']},
            {'id': 'P204', 'name': 'Water Filter System', 'price': 349.99, 'categories': ['Home Improvement', 'Plumbing']},
            {'id': 'P205', 'name': 'LED Light Bulbs (6-pack)', 'price': 29.99, 'categories': ['Lighting', 'Energy Saving']}
        ],
        'M004': [
            {'id': 'P301', 'name': 'Drill Master 2000', 'price': 1299.99, 'categories': ['Tools', 'Power Tools']},
            {'id': 'P302', 'name': 'Cordless Screwdriver', 'price': 149.99, 'categories': ['Tools', 'Power Tools']},
            {'id': 'P303', 'name': 'Tool Set (200pc)', 'price': 399.99, 'categories': ['Tools', 'Hand Tools']},
            {'id': 'P304', 'name': 'Workbench', 'price': 349.99, 'categories': ['Tools', 'Workshop']},
            {'id': 'P305', 'name': 'Safety Glasses', 'price': 19.99, 'categories': ['Safety', 'PPE']}
        ],
        'M005': [
            {'id': 'P401', 'name': 'Designer Backpack', 'price': 199.99, 'categories': ['Fashion', 'Bags']},
            {'id': 'P402', 'name': 'Leather Wallet', 'price': 79.99, 'categories': ['Fashion', 'Accessories']},
            {'id': 'P403', 'name': 'Sneakers', 'price': 129.99, 'categories': ['Footwear', 'Casual']},
            {'id': 'P404', 'name': 'Sunglasses', 'price': 149.99, 'categories': ['Fashion', 'Accessories']},
            {'id': 'P405', 'name': 'Smart Casual Watch', 'price': 249.99, 'categories': ['Fashion', 'Watches']}
        ]
    }
    
    # Return products for the specified manufacturer
    return product_templates.get(manufacturer_id, [])

def show_manufacturer_products(manufacturer: Dict[str, Any]):
    st.title(f"{manufacturer['manufacturerName']}")
    
    # Display manufacturer details
    st.subheader("Manufacturer Information")
    col1, col2 = st.columns(2)
    with col1:
        st.metric("Manufacturer ID", manufacturer['manufacturerID'])
        st.metric("Maximum Discount", f"{manufacturer['maxDiscount']*100:.0f}%")
    
    # Get mock products for this manufacturer
    products = get_mock_products(manufacturer['manufacturerID'])
    
    if not products:
        st.warning("No products found for this manufacturer.")
        return
    
    # Create a DataFrame for the products
    product_df = pd.DataFrame(products)
    
    # Format the price column
    product_df['Price'] = product_df['price'].apply(lambda x: f"${x:,.2f}")
    
    # Display the products in a table
    st.subheader("Products")
    st.dataframe(
        product_df[['id', 'name', 'categories', 'Price']].rename(columns={
            'id': 'Product ID',
            'name': 'Product Name',
            'categories': 'Categories'
        }),
        column_config={
            "Product ID": "Product ID",
            "Product Name": "Product Name",
            "Categories": "Categories",
            "Price": st.column_config.NumberColumn(
                "Price",
                format="$%.2f"
            )
        },
        hide_index=True,
        use_container_width=True
    )

def show_report(data):
    st.title("Manufacturer Report")
    
    # Get mock manufacturer data
    manufacturer_data = get_mock_manufacturer_data()
    
    # Check URL parameters for manufacturer selection
    manufacturer_id = st.query_params.get('manufacturer_id')
    
    # If a manufacturer is selected in the URL, show its details
    if manufacturer_id and manufacturer_data is not None:
        selected_manufacturer = manufacturer_data[manufacturer_data['manufacturerID'] == manufacturer_id]
        if not selected_manufacturer.empty:
            manufacturer = selected_manufacturer.iloc[0].to_dict()
            show_manufacturer_products(manufacturer)
            if st.button("← Back to Manufacturers"):
                del st.query_params['manufacturer_id']
                st.rerun()
            return
    
    if manufacturer_data is not None and not manufacturer_data.empty:
        # Format the numeric columns
        formatted_data = manufacturer_data.copy()
        for col in ['averageRetailPrice', 'minimumRetailPrice', 'maximumRetailPrice', 'retailPriceRange']:
            formatted_data[col] = formatted_data[col].apply(lambda x: f"${x:,.2f}")
        
        # Display the data table with clickable manufacturer names
        
        # Add column headers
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
        .manufacturer-link {
            color: #1E88E5;
            text-decoration: none;
            cursor: pointer;
        }
        .manufacturer-link:hover {
            text-decoration: underline;
        }
        </style>
        <div class='header-row'>
            <div style='display: grid; grid-template-columns: 1fr 2fr 1fr 1fr 1fr 1fr 1fr;'>
                <div>ID</div>
                <div>Manufacturer</div>
                <div>Total Products</div>
                <div>Avg. Price</div>
                <div>Min. Price</div>
                <div>Max. Price</div>
                <div>Price Range</div>
            </div>
        </div>
        """, unsafe_allow_html=True)
        
        # Add data rows with clickable manufacturer names
        for _, row in formatted_data.iterrows():
            # Create a unique key for this row
            row_key = f"row_{row['manufacturerID']}"
            
            # Create a clickable link for the manufacturer name
            st.markdown(f"""
            <div class='data-row' style='display: grid; grid-template-columns: 1fr 2fr 1fr 1fr 1fr 1fr 1fr; align-items: center;'>
                <div>{row['manufacturerID']}</div>
                <div>
                    <a class='manufacturer-link' href='?manufacturer_id={row['manufacturerID']}' target="_self">{row['manufacturerName']}</a>
                </div>
                <div>{row['totalProducts']}</div>
                <div>{row['averageRetailPrice']}</div>
                <div>{row['minimumRetailPrice']}</div>
                <div>{row['maximumRetailPrice']}</div>
                <div>{row['retailPriceRange']}</div>
            </div>
            """, unsafe_allow_html=True)
    else:
        st.warning("No manufacturer data available. Please check your database connection.")
    
    # Add a note about the data
    st.caption("This report shows manufacturer statistics including product counts and pricing information.")
