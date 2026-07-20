import pandas as pd
from sqlalchemy import create_engine

# File path
file_path = "data/processed/processed_feedback.csv"

# Read processed data
df = pd.read_csv(file_path)

# Create SQLite database
engine = create_engine("sqlite:///customer_feedback.db")

# Load into SQL table
df.to_sql("customer_feedback", con=engine, if_exists="replace", index=False)

print("Data loaded successfully into SQL database!")
print("Database Name: customer_feedback.db")
print("Table Name: customer_feedback")