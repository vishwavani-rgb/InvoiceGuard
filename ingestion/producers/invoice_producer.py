import json
import pandas as pd
from kafka import KafkaProducer
from dotenv import load_dotenv
import os

load_dotenv()

KAFKA_BOOTSTRAP_SERVERS = os.getenv("KAFKA_BOOTSTRAP_SERVERS")
KAFKA_TOPIC = os.getenv("KAFKA_TOPIC")


def create_producer():
    return KafkaProducer(
        bootstrap_servers=KAFKA_BOOTSTRAP_SERVERS,
        value_serializer=lambda value: json.dumps(value, default=str).encode("utf-8")
    )


def send_invoices(file_path):
    invoices = pd.read_csv(file_path)
    producer = create_producer()

    for invoice in invoices.to_dict(orient="records"):
        producer.send(KAFKA_TOPIC, value=invoice)
        print(f"Sent invoice: {invoice['invoice_number']}")

    producer.flush()
    producer.close()


if __name__ == "__main__":
    send_invoices("data/raw/invoices.csv")