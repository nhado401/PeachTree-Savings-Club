import streamlit as st
import pandas as pd

def show_report(data):
    st.title("Speaker Revenue Analysis")
    st.subheader("Actual vs Predicted Revenue for Speaker Units")
    
    # Create mock data that matches the SQL query structure
    mock_speaker_products = [
        {
            'productID': 'SPK101',
            'productName': 'Bluetooth Speaker X1',
            'retailPrice': 299.99,
            'discounted_quantity': 150,
            'discounted_revenue': 14998.50,  # 150 * 99.99
            'retail_quantity': 200,
            'retail_revenue': 59998.00  # 200 * 299.99
        },
        {
            'productID': 'SPK102',
            'productName': 'Home Theater System',
            'retailPrice': 799.99,
            'discounted_quantity': 80,
            'discounted_revenue': 63999.20,  # 80 * 799.99
            'retail_quantity': 50,
            'retail_revenue': 39999.50  # 50 * 799.99
        },
        {
            'productID': 'SPK103',
            'productName': 'Portable Speaker Pro',
            'retailPrice': 199.99,
            'discounted_quantity': 0,
            'discounted_revenue': 0.00,
            'retail_quantity': 300,
            'retail_revenue': 59997.00  # 300 * 199.99
        }
    ]
    
    # Create DataFrame from mock data
    df = pd.DataFrame(mock_speaker_products)
    
    # Calculate metrics based on the SQL query
    df['Total_Units_Sold'] = df['discounted_quantity'] + df['retail_quantity']
    df['Actual_Revenue'] = df['discounted_revenue'] + df['retail_revenue']
    df['Predicted_Revenue'] = (0.75 * df['discounted_quantity'] * df['retailPrice']) + df['retail_revenue']
    df['Actual_Predicted_Diff'] = df['Actual_Revenue'] - df['Predicted_Revenue']
    
    # Filter for significant differences (matching the WHERE clause in the SQL)
    df = df[abs(df['Actual_Predicted_Diff']) >= 5000].copy()
    
    # Calculate percentage difference
    df['Difference_Pct'] = (df['Actual_Predicted_Diff'] / df['Actual_Revenue']) * 100
    
    # Format for display
    display_cols = [
        'productName', 'retailPrice', 'discounted_quantity', 'retail_quantity',
        'Total_Units_Sold', 'Actual_Revenue', 'Predicted_Revenue', 
        'Actual_Predicted_Diff', 'Difference_Pct'
    ]
    
    # Display summary metrics
    total_actual = df['Actual_Revenue'].sum()
    total_predicted = df['Predicted_Revenue'].sum()
    total_difference = total_actual - total_predicted  # Actual - Predicted
    total_difference_pct = (total_difference / total_actual) * 100
    
    col1, col2, col3 = st.columns(3)
    with col1:
        st.metric("Total Actual Revenue", f"${total_actual:,.2f}")
    with col2:
        st.metric("Total Predicted Revenue", f"${total_predicted:,.2f}")
    with col3:
        st.metric("Difference (Actual - Predicted)", 
                 f"${total_difference:,.2f}",
                 f"{total_difference_pct:+.1f}%")
    
    # Display the detailed table
    st.subheader("Detailed Analysis by Product")
    
    # Format the display DataFrame
    display_df = df.rename(columns={
        'productName': 'Product',
        'retailPrice': 'Retail Price',
        'discounted_quantity': 'Discounted Units',
        'retail_quantity': 'Retail Units',
        'Total_Units_Sold': 'Total Units',
        'Actual_Revenue': 'Actual Revenue',
        'Predicted_Revenue': 'Predicted Revenue',
        'Actual_Predicted_Diff': 'Revenue Difference',
        'Difference_Pct': 'Difference %'
    })
    
    # Configure column display
    st.dataframe(
        display_df[[
            'Product', 'Retail Price', 'Discounted Units', 'Retail Units',
            'Total Units', 'Actual Revenue', 'Predicted Revenue',
            'Revenue Difference', 'Difference %'
        ]],
        column_config={
            'Retail Price': st.column_config.NumberColumn(
                'Retail Price',
                format="$%.2f"
            ),
            'Discounted Units': st.column_config.NumberColumn(
                'Discounted Units',
                format=",d"
            ),
            'Retail Units': st.column_config.NumberColumn(
                'Retail Units',
                format=",d"
            ),
            'Total Units': st.column_config.NumberColumn(
                'Total Units',
                format=",d"
            ),
            'Actual Revenue': st.column_config.NumberColumn(
                'Actual Revenue',
                format="$%,.2f"
            ),
            'Predicted Revenue': st.column_config.NumberColumn(
                'Predicted Revenue',
                format="$%,.2f"
            ),
            'Revenue Difference': st.column_config.NumberColumn(
                'Revenue Difference',
                format="$%,.2f"
            ),
            'Difference %': st.column_config.NumberColumn(
                'Difference %',
                format="%+.1f%%"
            )
        },
        hide_index=True,
        use_container_width=True
    )
    
    # Add explanatory notes
    st.markdown("""
    ### Notes:
    - **Predicted Revenue** assumes no discounts were offered, resulting in 25% fewer units sold for discounted items.
    - The 25% reduction in volume is based on marketing research showing that removing discounts typically reduces sales volume by 25%.
    - A positive difference indicates that the predicted revenue (without discounts) would be higher than the actual revenue.
    - A negative difference indicates that the current discount strategy is generating more revenue than the no-discount scenario.
    """)
    
    # Add a note about mock data
    st.caption("Note: This report is currently showing mock data. Connect to the database to view real data.")
    
    # In a real implementation, you would use a query like this:
    # 
    # Example of how the SQL query would be used with the database:
    # query = """
    # SELECT  
    #     p.productID,
    #     p.productName,
    #     p.retailPrice,
    #     COALESCE(d.discountPrice, p.retailPrice) as salePrice,
    #     COALESCE((p.retailPrice - d.discountPrice) / p.retailPrice * 100, 0) as discountPct,
    #     SUM(ps.quantity) as unitsSold
    # FROM  
    #     Product p
    # JOIN 
    #     ProductCategory pc ON p.productID = pc.productID
    # LEFT JOIN 
    #     ProductSale ps ON p.productID = ps.productID
    # LEFT JOIN 
    #     Discount d ON p.productID = d.productID AND ps.saleDate = d.saleDate
    # WHERE 
    #     pc.categoryName = 'Speakers'
    # GROUP BY 
    #     p.productID, p.productName, p.retailPrice, d.discountPrice
    # """
    # results = execute_query(query)
    # df = pd.DataFrame(results)
    # 
    # # Then perform the same calculations as above on the real data
    # df['actual_revenue'] = df['salePrice'] * df['unitsSold']
    # df['predicted_units'] = df.apply(
    #     lambda x: x['unitsSold'] * 0.75 if x['discountPct'] > 0 else x['unitsSold'],
    #     axis=1
    # )
    # df['predicted_revenue'] = df['retailPrice'] * df['predicted_units']
    # ... and so on ...
