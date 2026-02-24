import mysql.connector
import pandas as pd

def fetch_data(query):
    conn = mysql.connector.connect(
        host="localhost",
        user="root",
        password="vansh123",   # apna MySQL password
        database="tourism_db"
    )
    df = pd.read_sql(query, conn)
    conn.close()
    return df
