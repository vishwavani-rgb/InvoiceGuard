import os
import json
from dotenv import load_dotenv
from kafka import KafkaProducer

load_dotenv(override=True)

producer = KafkaProducer(
    bootstrap_servers=os.getenv("KAFKA_BOOTSTRAP_SERVERS"),
    value_serializer=lambda value: json.dumps(value, default=str).encode("utf-8")
)

invoice = {
    "invoice_number": "INV-KAFKA-TEST-004",
    "vendor_id": 1,
    "po_id": 1,
    "invoice_amount": 12000.00,
    "invoice_date": "2026-12-26",
    "due_date": "2027-01-25",
    "status": "pending"
}

producer.send(os.getenv("KAFKA_TOPIC"), value=invoice).get(timeout=15)
producer.flush()
producer.close()

print("New test invoice sent successfully!")
