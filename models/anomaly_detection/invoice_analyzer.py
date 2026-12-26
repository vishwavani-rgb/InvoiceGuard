import pandas as pd


def analyze_invoices(invoices):
    """
    Identify potentially risky invoices using rule-based detection.
    """

    invoices = invoices.copy()

    # Initialize risk columns
    invoices["risk_score"] = 0
    invoices["risk_reason"] = ""

    # Rule 1: Flag unusually high invoice amounts
    median_amount = invoices["invoice_amount"].median()
    high_amount_limit = median_amount * 1.5

    high_amount = invoices["invoice_amount"] >= high_amount_limit

    invoices.loc[high_amount, "risk_score"] += 40
    invoices.loc[high_amount, "risk_reason"] += "High invoice amount; "

    # Rule 2: Flag missing purchase order IDs
    missing_po = invoices["po_id"].isnull()

    invoices.loc[missing_po, "risk_score"] += 30
    invoices.loc[missing_po, "risk_reason"] += "Missing purchase order; "

    # Rule 3: Flag duplicate invoice numbers
    duplicates = invoices["invoice_number"].duplicated(keep=False)

    invoices.loc[duplicates, "risk_score"] += 50
    invoices.loc[duplicates, "risk_reason"] += "Duplicate invoice; "

    # Assign risk levels
    invoices["risk_level"] = "Low"

    invoices.loc[
        invoices["risk_score"] >= 70, "risk_level"
    ] = "High"

    invoices.loc[
        (invoices["risk_score"] >= 40) &
        (invoices["risk_score"] < 70), "risk_level"
    ] = "Medium"

    print("Invoice risk analysis completed!")

    return invoices