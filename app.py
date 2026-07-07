import os
from dotenv import load_dotenv
from sqlalchemy import create_engine, text

# 1. Load the hidden environment variables into system memory
load_dotenv()

SERVER = os.getenv("DB_SERVER")
DATABASE = os.getenv("DB_DATABASE")

# 2. Build a dynamic connection string using standard SQL Server Windows Auth
connection_string = (
    f"mssql+pyodbc://@{SERVER}/{DATABASE}?"
    "driver=ODBC+Driver+17+for+SQL+Server&"
    "trusted_connection=yes"
)

# 3. Initialize the SQLAlchemy database engine
engine = create_engine(connection_string)

print(f"🔄 Triggering connection boundary test to database: {DATABASE}...")

# 4. Use a Context Manager to open and automatically close the connection socket
try:
    with engine.connect() as connection:
        # Run a simple query to verify data extraction is working
        query = text("SELECT TOP 3 Name FROM Sales.Store;")
        result = connection.execute(query)
       
        print("\n🚀 SUCCESS! Connection context open and secure.\n")
        print("--- Sample Extract ---")
        for row in result:
            print(f"Store Name: {row[0]}")
           
except Exception as e:
    print(f"\n❌ Pipeline Connection Blocked.")
    print(f"Diagnostics: {e}")