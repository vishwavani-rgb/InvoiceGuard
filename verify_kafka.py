from sqlalchemy import text
from ingestion.db_connection import engine

with engine.connect() as conn:
    result = conn.execute(text("""
        SELECT invoice_number, vendor_id, invoice_amount, status
        FROM invoices
        WHERE invoice_number = 'INV-KAFKA-TEST-004'
    """))
    print(result.fetchall())
