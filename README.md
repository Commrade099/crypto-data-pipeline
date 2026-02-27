# Real-Time Crypto Data Pipeline

An end-to-end real-time streaming pipeline built using Apache Kafka, PostgreSQL, Docker, and Streamlit.

## 📌 Overview

This project simulates live cryptocurrency price streaming and processes data through an event-driven architecture:

Producer → Kafka → Consumer → PostgreSQL → Streamlit Dashboard

The system demonstrates real-time data ingestion, processing, storage, and visualization.

---

## 🏗 Architecture

1. Python Producer generates crypto price data.
2. Kafka handles message streaming and decouples services.
3. Consumer reads messages from Kafka.
4. Data is stored in PostgreSQL.
5. Streamlit dashboard visualizes live data.

---

## 🛠 Tech Stack

- Python
- Apache Kafka (Confluent 7.5.0)
- PostgreSQL 15
- Docker & Docker Compose
- Streamlit

---

## 🚀 How to Run

### 1. Start Infrastructure

```bash
docker-compose up -d
2. Run Producer
python producer/producer.py
3. Run Streamlit Dashboard
streamlit run dashboard/app.py

4.Open in browser:

http://localhost:8501
⚙ Features

* Real-time crypto price simulation

* Event-driven architecture

* Kafka-based message streaming

* Persistent storage using PostgreSQL

* Live interactive dashboard

📈 Future Improvements

* Add multiple crypto symbols (ETH, SOL, etc.)

* Implement Kafka partitions & consumer groups

* Add REST API layer

* Deploy using cloud infrastructure