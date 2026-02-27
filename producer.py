import requests
import json
import time
from kafka import KafkaProducer

producer = KafkaProducer(
    bootstrap_servers='localhost:9092',
    value_serializer=lambda x: json.dumps(x).encode('utf-8')
)

URL = "https://api.coingecko.com/api/v3/simple/price?ids=bitcoin&vs_currencies=usd"

while True:
    try:
        response = requests.get(URL, timeout=10)

        if response.status_code != 200:
            print("API Error:", response.status_code)
            time.sleep(5)
            continue

        data = response.json()

        if "bitcoin" not in data or "usd" not in data["bitcoin"]:
            print("Unexpected API response:", data)
            time.sleep(5)
            continue

        message = {
            "symbol": "BTC",
            "price": data["bitcoin"]["usd"],
            "timestamp": time.time()
        }

        producer.send("crypto_topic", value=message)
        print("Sent:", message)

    except Exception as e:
        print("Error:", e)

    time.sleep(5)