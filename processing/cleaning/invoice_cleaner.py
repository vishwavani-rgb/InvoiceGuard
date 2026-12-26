def clean_invoices(invoices):
    """
    Remove duplicate and invalid invoice records.
    """

    invoices = invoices.copy()

    initial_count = len(invoices)

    # Remove duplicate invoice numbers
    invoices = invoices.drop_duplicates(
        subset=["invoice_number"],
        keep="first"
    )

    # Remove invoices with invalid or non-positive amounts
    invoices = invoices[invoices["invoice_amount"] > 0]

    # Remove records without an invoice number
    invoices = invoices.dropna(subset=["invoice_number"])

    removed_count = initial_count - len(invoices)

    print(f"Cleaning completed.")
    print(f"Records removed: {removed_count}")
    print(f"Records remaining: {len(invoices)}")

    return invoices