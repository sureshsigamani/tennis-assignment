import sqlite3
import pandas as pd

# Load CSV
df = pd.read_csv("tournaments.csv")

# Create database connection
conn = sqlite3.connect("tennis.db")

# Save to database
df.to_sql("tournaments", conn, if_exists="replace", index=False)

conn.close()

print("Data saved to tennis.db successfully")