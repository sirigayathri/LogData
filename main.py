import pandas as pd
import snowflake.connector

# Load CSV file
df = pd.read_csv("logs.csv")

# Connect to Snowflake
conn = snowflake.connector.connect(
    user='sirikuragayathri',
    password='Snowflake2026Data',   # your password
    account='JPPFUPV-NO37781'
)

cursor = conn.cursor()

# Insert data into table
for _, row in df.iterrows():
    query = f"""
    INSERT INTO log_db.log_schema.logs (id, timestamp, log_level, message)
    VALUES ({row['id']}, '{row['timestamp']}', '{row['log_level']}', '{row['message']}')
    """
    cursor.execute(query)

print("Data Inserted Successfully!")

conn.close()