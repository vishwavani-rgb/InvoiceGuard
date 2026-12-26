import pandas as pd


def build_intermediate(invoices):
    invoices = invoices.copy()

    invoices["invoice_date"] = pd.to_datetime(invoices["invoice_date"])
    invoices["due_date"] = pd.to_datetime(invoices["due_date"])

    invoices["days_until_due"] = (
        invoices["due_date"] - invoices["invoice_date"]
    ).dt.days

    invoices["invoice_year"] = invoices["invoice_date"].dt.year
    invoices["invoice_month"] = invoices["invoice_date"].dt.month

    print("Intermediate transformation completed!")
    print(f"Records processed: {len(invoices)}")

    return invoices