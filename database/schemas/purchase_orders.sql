CREATE TABLE IF NOT EXISTS purchase_orders (
    po_id SERIAL PRIMARY KEY,
    po_number VARCHAR(50) UNIQUE NOT NULL,
    vendor_id INT REFERENCES vendors(vendor_id),
    po_amount NUMERIC(12,2) NOT NULL,
    po_date DATE,
    status VARCHAR(30) DEFAULT 'approved',
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);