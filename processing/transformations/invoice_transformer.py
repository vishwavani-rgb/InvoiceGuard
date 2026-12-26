import pandas as pd


def transform_invoices(invoices):
    """
    Clean and transform invoice data.
    """

    # Work on a copy so the original data stays unchanged
    invoices = invoices.copy()

    # Convert invoice dates into datetime format
    invoices["invoice_date"] = pd.to_datetime(
        invoices["invoice_date"]
    )

    invoices["due_date"] = pd.to_datetime(
        invoices["due_date"]
    )

    # Convert invoice amount to numeric
    invoices["invoice_amount"] = pd.to_numeric(
        invoices["invoice_amount"],
        errors="coerce"
    )

    # Remove rows with missing essential values
    invoices = invoices.dropna(
        subset=[
            "invoice_number",
            "vendor_id",
            "invoice_amount",
            "invoice_date"
        ]
    )

    # Add a column showing the invoice year
    invoices["invoice_year"] = invoices["invoice_date"].dt.year

    print(f"Transformation completed: {len(invoices)} invoices")

    return invoices