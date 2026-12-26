import pandas as pd

from warehouse.intermediate.invoice_intermediate import build_intermediate
from warehouse.marts.invoice_mart import build_invoice_mart

invoices = pd.read_csv("data/raw/invoices.csv")

intermediate = build_intermediate(invoices)

mart = build_invoice_mart(intermediate)

print("\nFinal Invoice Mart:")
print(mart)