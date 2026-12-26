from ingestion.db_connection import engine
from sqlalchemy import text

with engine.connect() as conn:
    result = conn.execute(
        text("""
            SELECT invoice_number, vendor_id, invoice_amount, status
            FROM staging_invoices
            ORDER BY staging_id
        """)
    )

    print("Staging table records:")

    for row in result:
        print(row)