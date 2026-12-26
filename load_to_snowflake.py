from pathlib import Path
import os

import snowflake.connector
from dotenv import load_dotenv
from sqlalchemy import text

from ingestion.db_connection import engine

load_dotenv(Path(__file__).resolve().parent / ".env", override=True)

# Extract records from PostgreSQL
with engine.connect() as pg_conn:
    rows = pg_conn.execute(text("""
        SELECT invoice_number, vendor_id, invoice_amount,
               invoice_date, due_date, status
        FROM invoices
    """)).fetchall()

print(f"Extracted {len(rows)} invoices from PostgreSQL.")

if not rows:
    print("No invoices to load.")
    raise SystemExit(0)

# Connect to Snowflake
sf_conn = snowflake.connector.connect(
    account=os.getenv("SNOWFLAKE_ACCOUNT"),
    user=os.getenv("SNOWFLAKE_USER"),
    password=os.getenv("SNOWFLAKE_PASSWORD"),
    warehouse=os.getenv("SNOWFLAKE_WAREHOUSE"),
    database=os.getenv("SNOWFLAKE_DATABASE"),
    schema=os.getenv("SNOWFLAKE_SCHEMA"),
    role=os.getenv("SNOWFLAKE_ROLE"),
)

try:
    cur = sf_conn.cursor()

    cur.executemany("""
        MERGE INTO INVOICEGUARD_DB.RAW.RAW_INVOICES target
        USING (
            SELECT %s AS INVOICE_NUMBER,
                   %s AS VENDOR_ID,
                   %s AS INVOICE_AMOUNT,
                   %s AS INVOICE_DATE,
                   %s AS DUE_DATE,
                   %s AS STATUS
        ) source
        ON target.INVOICE_NUMBER = source.INVOICE_NUMBER
        WHEN MATCHED THEN UPDATE SET
            VENDOR_ID = source.VENDOR_ID,
            INVOICE_AMOUNT = source.INVOICE_AMOUNT,
            INVOICE_DATE = source.INVOICE_DATE,
            DUE_DATE = source.DUE_DATE,
            STATUS = source.STATUS
        WHEN NOT MATCHED THEN INSERT (
            INVOICE_NUMBER, VENDOR_ID, INVOICE_AMOUNT,
            INVOICE_DATE, DUE_DATE, STATUS
        ) VALUES (
            source.INVOICE_NUMBER, source.VENDOR_ID,
            source.INVOICE_AMOUNT, source.INVOICE_DATE,
            source.DUE_DATE, source.STATUS
        )
    """, [tuple(row) for row in rows])

    sf_conn.commit()

    cur.execute("SELECT COUNT(*) FROM INVOICEGUARD_DB.RAW.RAW_INVOICES")
    print("Snowflake total records:", cur.fetchone()[0])
    print("PostgreSQL to Snowflake load completed!")

    cur.close()
finally:
    sf_conn.close()
