import pandas as pd
from warehouse.intermediate.invoice_intermediate import build_intermediate

invoices = pd.read_csv("data/raw/invoices.csv")

result = build_intermediate(invoices)

print("\nIntermediate records:")
print(result[
    ["invoice_number", "days_until_due", "invoice_year", "invoice_month"]
])