import sqlite3
from contextlib import closing
from datetime import date, timedelta
from pathlib import Path

DB = Path(__file__).parent / "orders.db"


def days_ago(n):
    return str(date.today() - timedelta(days=n))


def setup():
    """Create orders.db with sample orders. Existing rows are left alone."""
    with closing(sqlite3.connect(DB)) as con, con:
        con.execute("""CREATE TABLE IF NOT EXISTS orders (
            order_id     TEXT PRIMARY KEY,
            item         TEXT NOT NULL,
            status       TEXT NOT NULL CHECK (status IN ('processing', 'in transit', 'delivered')),
            delivered_on TEXT
        )""")
        con.executemany(
            "INSERT OR IGNORE INTO orders VALUES (?, ?, ?, ?)",
            [
                ("A1001", "earbuds", "delivered", days_ago(7)),
                ("A1002", "backpack", "delivered", days_ago(42)),
                ("A1003", "kettle", "in transit", None),
                ("A1004", "phone case", "processing", None),
            ],
        )


def get_order(order_id):
    """Read one order. The connection is read-only, so it cannot change data."""
    with closing(sqlite3.connect(DB.as_uri() + "?mode=ro", uri=True)) as con:
        con.row_factory = sqlite3.Row
        row = con.execute(
            "SELECT item, status, delivered_on FROM orders WHERE order_id = ?",
            (order_id,),
        ).fetchone()
    return dict(row) if row else None

def save_ticket(question):
    """Save a question for a human agent and return the ticket number."""
    with closing(sqlite3.connect(DB)) as con, con:
        con.execute("""CREATE TABLE IF NOT EXISTS tickets (
            ticket_id INTEGER PRIMARY KEY,
            question  TEXT NOT NULL,
            created   TEXT DEFAULT CURRENT_TIMESTAMP
        )""")
        return con.execute("INSERT INTO tickets (question) VALUES (?)", (question,)).lastrowid


if __name__ == "__main__":
    setup()
    with closing(sqlite3.connect(DB)) as con:
        for row in con.execute("SELECT * FROM orders"):
            print(row)