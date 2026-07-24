"""
Seeds a local SQLite database with the same Froyo-franchise schema used
throughout this codelab series (products, ingredients, allergens,
suppliers, and their relationships) -- a stand-in for the 400 PDF
recipe/supplier sheets processed via BigQuery Knowledge Catalog in
Session 01.
"""
import sqlite3

DB = "froyo_data.db"


def seed(db_path=DB):
    con = sqlite3.connect(db_path)
    cur = con.cursor()
    cur.executescript(
        """
        CREATE TABLE IF NOT EXISTS product (
            product_id TEXT PRIMARY KEY, product_name TEXT, category TEXT, stability TEXT
        );
        CREATE TABLE IF NOT EXISTS ingredient (
            ingredient_id TEXT PRIMARY KEY, ingredient_name TEXT, purity TEXT
        );
        CREATE TABLE IF NOT EXISTS allergen (
            allergen_name TEXT PRIMARY KEY
        );
        CREATE TABLE IF NOT EXISTS supplier (
            supplier_id TEXT PRIMARY KEY, supplier_name TEXT, facility_grade TEXT
        );
        CREATE TABLE IF NOT EXISTS consistsof (
            product_id TEXT, ingredient_id TEXT
        );
        CREATE TABLE IF NOT EXISTS containsallergen (
            ingredient_id TEXT, allergen_name TEXT
        );
        CREATE TABLE IF NOT EXISTS suppliedby (
            ingredient_id TEXT, supplier_id TEXT
        );
        CREATE TABLE IF NOT EXISTS live_orders (
            order_id INTEGER PRIMARY KEY AUTOINCREMENT,
            customer_name TEXT, product_id TEXT, quantity INTEGER,
            order_status TEXT DEFAULT 'Pending',
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        );
        """
    )

    products = [
        ("P1", "Midnight Swirl", "Signature", "Frozen"),
        ("P2", "Mango Tango", "Fruit", "Frozen"),
        ("P3", "Vanilla Bean Classic", "Classic", "Frozen"),
    ]
    ingredients = [
        ("I1", "Cocoa Powder", "Food Grade"),
        ("I2", "Dairy Base", "Grade A"),
        ("I3", "Emulsifier X", "Industrial"),
        ("I4", "Mango Puree", "Food Grade"),
    ]
    allergens = [("Soy",), ("Dairy",)]
    suppliers = [
        ("S1", "CocoaWorks Ltd", "A"),
        ("S2", "DairyBest Co", "A"),
        ("S3", "PureEmulsion Inc", "B"),
    ]
    consistsof = [("P1", "I1"), ("P1", "I2"), ("P1", "I3"), ("P2", "I4"), ("P3", "I2")]
    containsallergen = [("I1", "Soy"), ("I2", "Dairy"), ("I3", "Soy")]
    suppliedby = [("I1", "S1"), ("I2", "S2"), ("I3", "S3")]

    cur.executemany("INSERT OR IGNORE INTO product VALUES (?,?,?,?)", products)
    cur.executemany("INSERT OR IGNORE INTO ingredient VALUES (?,?,?)", ingredients)
    cur.executemany("INSERT OR IGNORE INTO allergen VALUES (?)", allergens)
    cur.executemany("INSERT OR IGNORE INTO supplier VALUES (?,?,?)", suppliers)
    cur.executemany("INSERT INTO consistsof VALUES (?,?)", consistsof)
    cur.executemany("INSERT INTO containsallergen VALUES (?,?)", containsallergen)
    cur.executemany("INSERT INTO suppliedby VALUES (?,?)", suppliedby)

    con.commit()
    con.close()
    print(f"Seeded {db_path}")


if __name__ == "__main__":
    seed()
