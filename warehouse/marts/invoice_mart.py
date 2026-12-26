def build_invoice_mart(invoices):
    invoices = invoices.copy()

    mart = invoices[
        [
            "invoice_number",
            "vendor_id",
            "invoice_amount",
            "status",
            "invoice_year",
            "invoice_month",
            "days_until_due"
        ]
    ].copy()

    mart["payment_status"] = mart["status"].apply(
        lambda x: "Paid" if x == "paid" else "Unpaid"
    )

    print("Invoice mart created successfully!")
    print(f"Total invoices: {len(mart)}")

    return mart