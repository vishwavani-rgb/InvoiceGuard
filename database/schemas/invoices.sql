CREATE TABLE IF NOT EXISTS invoices (
    invoice_id SERIAL PRIMARY KEY,
    invoice_number VARCHAR(50) NOT NULL,
    vendor_id INT REFERENCES vendors(vendor_id),
    po_id INT REFERENCES purchase_orders(po_id),
    invoice_amount NUMERIC(12,2) NOT NULL,
    invoice_date DATE,
    due_date DATE,
    status VARCHAR(30) DEFAULT 'pending',
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);