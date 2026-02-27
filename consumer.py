from kafka import KafkaConsumer
import json
import psycopg2

consumer = KafkaConsumer(
    'crypto_topic',
    bootstrap_servers='localhost:9092',
    value_deserializer=lambda x: json.loads(x.decode('utf-8'))
)

conn = psycopg2.connect(
    dbname="crypto_db",
    user="admin",
    password="admin",
    host="localhost",
    port=5432
)

cursor = conn.cursor()

print("Consumer started...")

for message in consumer:
    data = message.value

    cursor.execute(
        "INSERT INTO crypto_prices (symbol, price, timestamp) VALUES (%s, %s, %s)",
        (data["symbol"], data["price"], data["timestamp"])
    )
    conn.commit()

    print("Stored:", data)