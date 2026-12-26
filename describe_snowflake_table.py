from pathlib import Path
import os
import snowflake.connector
from dotenv import load_dotenv

load_dotenv(Path(__file__).resolve().parent / ".env", override=True)

conn = snowflake.connector.connect(
    account=os.getenv("SNOWFLAKE_ACCOUNT"),
    user=os.getenv("SNOWFLAKE_USER"),
    password=os.getenv("SNOWFLAKE_PASSWORD"),
    warehouse=os.getenv("SNOWFLAKE_WAREHOUSE"),
    database=os.getenv("SNOWFLAKE_DATABASE"),
    schema=os.getenv("SNOWFLAKE_SCHEMA"),
    role=os.getenv("SNOWFLAKE_ROLE"),
)

try:
    cur = conn.cursor()
    cur.execute("DESC TABLE INVOICEGUARD_DB.RAW.RAW_INVOICES")
    for row in cur.fetchall():
        print(row[0], "|", row[1])
    cur.close()
finally:
    conn.close()
