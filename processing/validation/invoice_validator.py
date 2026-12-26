def validate_invoices(invoices):
    """
    Validate invoice records before database loading.
    """

    errors = []

    # Check required columns
    required_columns = [
        "invoice_number",
        "vendor_id",
        "invoice_amount",
        "invoice_date",
        "due_date"
    ]

    for column in required_columns:
        if column not in invoices.columns:
            errors.append(f"Missing column: {column}")

    if errors:
        for error in errors:
            print("ERROR:", error)
        return False

    # Check missing invoice numbers
    if invoices["invoice_number"].isnull().any():
        errors.append("Missing invoice numbers found")

    # Check duplicate invoice numbers
    if invoices["invoice_number"].duplicated().any():
        errors.append("Duplicate invoice numbers found")

    # Check invalid invoice amounts
    if (invoices["invoice_amount"] <= 0).any():
        errors.append("Invalid invoice amounts found")

    # Check invalid dates
    if invoices["invoice_date"].isnull().any():
        errors.append("Invalid invoice dates found")

    if invoices["due_date"].isnull().any():
        errors.append("Invalid due dates found")

    # Check due date is not before invoice date
    if (invoices["due_date"] < invoices["invoice_date"]).any():
        errors.append("Due date cannot be before invoice date")

    if errors:
        print("\nValidation failed:")
        for error in errors:
            print("-", error)
        return False

    print("All invoice validation checks passed!")
    return True