# Simple DB setup script to create tables and insert sample data
from app.db import init_db, engine
from sqlalchemy import text

def seed():
    with engine.connect() as conn:
        conn.execute(text("""
        CREATE TABLE IF NOT EXISTS products (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL,
            description TEXT,
            price REAL NOT NULL DEFAULT 0.0,
            sku TEXT
        );
        """))
        conn.execute(text("DELETE FROM products;"))
        conn.execute(text("INSERT INTO products (name, description, price, sku) VALUES ('Audífonos X100', 'Audífonos inalámbricos resistentes al agua', 59.99, 'AX100');"))
        conn.execute(text("INSERT INTO products (name, description, price, sku) VALUES ('Cargador Rápido 30W', 'Cargador USB-C', 19.99, 'CR30');"))
        conn.commit()

if __name__ == '__main__':
    init_db()
    seed()
    print('DB initialized and seeded.')