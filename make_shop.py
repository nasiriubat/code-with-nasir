"""Makes shop.db, the small example shop. Run it again to start fresh."""
import sqlite3
from pathlib import Path

Path("shop.db").unlink(missing_ok=True)
db = sqlite3.connect("shop.db")
db.executescript("""
create table customers (id integer primary key, name text, city text);
create table orders (
    id integer primary key,
    customer_id integer,
    product text,
    price real,
    day text
);
""")
db.executemany("insert into customers values (?, ?, ?)", [
    (1, "Amin", "Tampere"),
    (2, "Leo", "Berlin"),
    (3, "Omar", "Dhaka"),
    (4, "Jonas", "Oslo"),
    (5, "Ravi", "London"),
])
db.executemany("insert into orders values (?, ?, ?, ?, ?)", [
    (1, 1, "Keyboard", 49, "2026-12-01"),
    (2, 3, "Mouse", 19, "2026-12-02"),
    (3, 1, "Monitor", 180, "2026-12-03"),
    (4, 2, "Cable", 9, "2026-12-05"),
    (5, 5, "Keyboard", 49, "2026-12-08"),
    (6, 3, "Webcam", 65, "2026-12-09"),
    (7, 2, "Monitor", 180, "2026-12-11"),
    (8, 1, "Cable", 9, "2026-12-14"),
])
db.commit()
db.close()
print("shop.db is ready: 5 customers, 8 orders")
