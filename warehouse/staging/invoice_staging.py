
from sqlalchemy import text
from ingestion.db_connection import engine


def load_staging(invoices):

    inserted_count = 0
    skipped_count = 0

    with engine.begin() as conn:

        for _, row in invoices.iterrows():

            existing = conn.execute(
                text("""
                    SELECT staging_id
                    FROM staging_invoices
                    WHERE invoice_number = :invoice_number
                """),
                {"invoice_number": row["invoice_number"]}
            ).fetchone()

            if existing:
                skipped_count += 1
                continue

            conn.execute(
                text("""
                    INSERT INTO staging_invoices (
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
                row.to_dict()
            )

            inserted_count += 1

    print(f"Staging inserted: {inserted_count}")
    print(f"Staging duplicates skipped: {skipped_count}")
