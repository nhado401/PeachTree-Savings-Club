import streamlit as st
import pandas as pd

def show_report(data):
    st.title("Category Report")
    
    # For demo purposes, we'll create mock data that matches the SQL query structure
    # In a real app, this would come from the database
    mock_data = [
        {
            'categoryName': 'Electronics',
            'productsOffered': 25,
            'manufacturers': 8,
            'averageRetailPrice': 349.99,
            'revenue': 125000.50
        },
        {
            'categoryName': 'Home & Kitchen',
            'productsOffered': 42,
            'manufacturers': 12,
            'averageRetailPrice': 89.99,
            'revenue': 187500.75
        },
        {
            'categoryName': 'Clothing',
            'productsOffered': 35,
            'manufacturers': 15,
            'averageRetailPrice': 45.50,
            'revenue': 98500.25
        },
        {
            'categoryName': 'Sports & Outdoors',
            'productsOffered': 28,
            'manufacturers': 10,
            'averageRetailPrice': 129.99,
            'revenue': 112000.00
        },
        {
            'categoryName': 'Beauty & Personal Care',
            'productsOffered': 31,
            'manufacturers': 9,
            'averageRetailPrice': 24.99,
            'revenue': 78500.50
        }
    ]
    
    # Create DataFrame from mock data
    category_df = pd.DataFrame(mock_data)
    
    # Sort by category name as per requirements
    category_df = category_df.sort_values('categoryName')
    
    # Display the data in a table
    st.dataframe(
        category_df.rename(columns={
            'categoryName': 'Category',
            'productsOffered': 'Products Offered',
            'manufacturers': 'Manufacturers',
            'averageRetailPrice': 'Avg. Retail Price',
            'revenue': 'Total Revenue'
        }),
        column_config={
            'Category': 'Category',
            'Products Offered': st.column_config.NumberColumn(
                'Products Offered',
                format='%d'
            ),
            'Manufacturers': st.column_config.NumberColumn(
                'Manufacturers',
                format='%d'
            ),
            'Avg. Retail Price': st.column_config.NumberColumn(
                'Avg. Retail Price',
                format='$%.2f'
            ),
            'Total Revenue': st.column_config.NumberColumn(
                'Total Revenue',
                format='$%,.2f'
            )
        },
        hide_index=True,
        use_container_width=True
    )
    
    # Add a note about mock data
    st.caption("Note: This report is currently showing mock data. Connect to the database to view real data.")
    
    # In a real implementation, you would use the SQL query like this:
    # query = """
    # SELECT  
    #     pc.categoryName AS categoryName,  
    #     COUNT(DISTINCT p.productID) AS productsOffered,  
    #     COUNT(DISTINCT m.manufacturerID) AS manufacturers,  
    #     ROUND(AVG(p.retailPrice), 2) AS averageRetailPrice,  
    #     ROUND(SUM(COALESCE(dd.discountPrice, p.retailPrice) * ps.saleQuantity), 2) AS revenue 
    # FROM  
    #     `Product` p  
    # LEFT JOIN 
    #     `ProductCategory` pc ON p.productID = pc.productID 
    # LEFT JOIN  
    #     `Manufacturer` m ON p.manufacturerID = m.manufacturerID  
    # LEFT JOIN  
    #     `ProductSale` ps ON p.productID = ps.productID  
    # LEFT JOIN  
    #     `ProductDiscount` dd ON ps.saleDate = dd.saleDate  
    # GROUP BY  
    #     p.category  
    # ORDER BY  
    #     pc.category ASC
    # """
    # results = execute_query(query)
    # category_df = pd.DataFrame(results)
