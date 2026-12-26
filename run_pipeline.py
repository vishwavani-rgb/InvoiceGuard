
from pathlib import Path

from ingestion.extract.invoice_extractor import extract_invoices
from processing.cleaning.invoice_cleaner import clean_invoices
from processing.transformations.invoice_transformer import transform_invoices
from processing.validation.invoice_validator import validate_invoices
from warehouse.staging.invoice_staging import load_staging
from ingestion.load_invoices import load_invoices


def run_pipeline():

    print("\n========== INVOICEGUARD ETL PIPELINE ==========\n")

    file_path = Path(__file__).parent / "data" / "raw" / "invoices.csv"

    # 1. Extract
    invoices = extract_invoices(file_path)

    if invoices is None:
        raise RuntimeError("Invoice extraction failed.")

    # 2. Clean
    invoices = clean_invoices(invoices)

    # 3. Transform
    invoices = transform_invoices(invoices)

    # 4. Validate
    if not validate_invoices(invoices):
        raise RuntimeError("Invoice validation failed.")

    # 5. Load into staging
    load_staging(invoices)

    # 6. Load into final invoices table
    load_invoices(invoices)

    print("\n========== PIPELINE COMPLETED SUCCESSFULLY ==========")


if __name__ == "__main__":
    run_pipeline()
