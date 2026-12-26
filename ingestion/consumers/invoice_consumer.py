
import os
import json
from dotenv import load_dotenv
from kafka import KafkaConsumer
from sqlalchemy import text

from ingestion.db_connection import engine

load_dotenv()

KAFKA_BOOTSTRAP_SERVERS = os.getenv("KAFKA_BOOTSTRAP_SERVERS")
KAFKA_TOPIC = os.getenv("KAFKA_TOPIC")


def save_invoice(invoice):

    with engine.begin() as conn:

        existing = conn.execute(
            text("""
                SELECT invoice_id
                FROM invoices
                WHERE invoice_number = :invoice_number
            """),
            {"invoice_number": invoice["invoice_number"]}
        ).fetchone()

        if existing:
            print(f"Duplicate skipped: {invoice['invoice_number']}")
            return

        conn.execute(
            text("""
                INSERT INTO invoices (
                    invoice_number,
                    vendor_id,
                    po_id,
                    invoice_amount,
                    invoice_date,
                    due_date,
                    status
                )
                VALUES (
                    :invoice_number,
                    :vendor_id,
                    :po_id,
                    :invoice_amount,
                    :invoice_date,
                    :due_date,
                    :status
                )
            """),
            invoice
        )

        print(f"Saved to PostgreSQL: {invoice['invoice_number']}")


def create_consumer():

    return KafkaConsumer(
        KAFKA_TOPIC,
        bootstrap_servers=KAFKA_BOOTSTRAP_SERVERS,
        auto_offset_reset="earliest",
        enable_auto_commit=False,
        group_id="invoiceguard-db-consumer",
        value_deserializer=lambda message: json.loads(
            message.decode("utf-8")
        )
    )


if __name__ == "__main__":

    consumer = create_consumer()

    print("Listening for invoice messages...")

    try:
        for message in consumer:
            invoice = message.value

            print(f"Received: {invoice['invoice_number']}")

            save_invoice(invoice)

            consumer.commit()

    except KeyboardInterrupt:
        print("Consumer stopped.")

    finally:
        consumer.close()
