import streamlit as st
import pandas as pd
import snowflake.connector

st.title("📊 Log Data Analytics Dashboard")

# Upload file
uploaded_file = st.file_uploader("Upload Log CSV File", type=["csv"])

if uploaded_file:
    df = pd.read_csv(uploaded_file)

    st.subheader("📄 Uploaded Data")
    st.write(df)

    # Show analysis
    st.subheader("📊 Log Level Count")
    st.write(df['log_level'].value_counts())

    # Connect to Snowflake
    conn = snowflake.connector.connect(
        user='sirikuragayathri',
        password='Snowflake2026Data',
        account='JPPFUPV-NO37781'
    )

    cursor = conn.cursor()

    # Insert into Snowflake
    for _, row in df.iterrows():
        cursor.execute(f"""
            INSERT INTO log_db.log_schema.logs (id, timestamp, log_level, message)
            VALUES ({row['id']}, '{row['timestamp']}', '{row['log_level']}', '{row['message']}')
        """)

    st.success("✅ Data uploaded to Snowflake successfully!")

    conn.close()