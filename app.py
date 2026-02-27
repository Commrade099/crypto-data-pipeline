import streamlit as st
import psycopg2
import pandas as pd
import time

st.set_page_config(page_title="Crypto Pipeline Dashboard", layout="wide")

st.title("🚀 Real-Time Crypto Data Pipeline")
st.subheader("Bitcoin Price Streaming from Kafka → PostgreSQL")

def load_data():
    conn = psycopg2.connect(
        dbname="crypto_db",
        user="admin",
        password="admin",
        host="localhost",
        port=5432
    )

    query = """
        SELECT timestamp, price 
        FROM crypto_prices
        ORDER BY id DESC
        LIMIT 100
    """

    df = pd.read_sql(query, conn)
    conn.close()

    df = df.sort_values("timestamp")
    return df


placeholder = st.empty()

while True:
    df = load_data()

    with placeholder.container():
        st.metric("Latest BTC Price (USD)", f"${df['price'].iloc[-1]:,.2f}")
        st.line_chart(df.set_index("timestamp")["price"])

    time.sleep(5)