import pymysql
from dotenv import load_dotenv
import os

def get_db_connection():
    """
    Create and return a database connection
    """
    load_dotenv()
    return pymysql.connect(
        host=os.getenv('DB_HOST', 'localhost'),
        port=int(os.getenv('DB_PORT', 3306)),
        user=os.getenv('DB_USER', 'gatechUser'),
        password=os.getenv('DB_PASSWORD', 'gatech123'),
        database=os.getenv('DB_NAME', 'cs6400_fa25_team038'),
        cursorclass=pymysql.cursors.DictCursor
    )

def execute_query(query, params=None):
    """
    Execute a SQL query and return the results
    
    Args:
        query (str): SQL query to execute
        params (tuple, optional): Parameters for the query. Defaults to None.
    
    Returns:
        list: List of dictionaries containing the query results
    """
    connection = get_db_connection()
    try:
        with connection.cursor() as cursor:
            cursor.execute(query, params or ())
            if query.strip().upper().startswith('SELECT'):
                return cursor.fetchall()
            connection.commit()
            return cursor.rowcount
    except Exception as e:
        connection.rollback()
        raise e
    finally:
        connection.close()
