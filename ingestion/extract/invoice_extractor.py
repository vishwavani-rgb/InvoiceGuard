import pandas as pd

def extract_invoices(file_path):
    """
    Read and validate invoice data from a CSV file.
    """
    try:
        invoices = pd.read_csv(file_path)

        # Check for missing values
        if invoices.isnull().sum().sum() > 0:
            print("Warning: Missing values found!")
        else:
            print("No missing values found.")

        # Check for invalid invoice amounts
        if (invoices["invoice_amount"] <= 0).any():
            print("Warning: Invalid invoice amounts found!")
        else:
            print("Invoice amounts are valid.")

        print(f"Successfully extracted {len(invoices)} invoices.")

        return invoices

    except FileNotFoundError:
        print("Error: Invoice file not found.")
        return None

    except Exception as error:
        print(f"Extraction failed: {error}")
        return None