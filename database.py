import sqlite3

DB_NAME = "tailor.db"


def connect():
    return sqlite3.connect(DB_NAME)


def create_tables():
    conn = connect()
    cur = conn.cursor()

    cur.execute("""
        CREATE TABLE IF NOT EXISTS customers (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL,
            phone TEXT NOT NULL,
            address TEXT
        )
    """)

    cur.execute("""
        CREATE TABLE IF NOT EXISTS measurements (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            customer_id INTEGER NOT NULL,
            qameez TEXT,
            shalwar TEXT,
            kurta TEXT,
            coat TEXT,
            FOREIGN KEY (customer_id) REFERENCES customers(id)
        )
    """)

    cur.execute("""
        CREATE TABLE IF NOT EXISTS orders (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            customer_id INTEGER NOT NULL,
            cloth_type TEXT NOT NULL,
            rate REAL NOT NULL,
            advance REAL NOT NULL,
            balance REAL NOT NULL,
            status TEXT NOT NULL DEFAULT 'pending',
            FOREIGN KEY (customer_id) REFERENCES customers(id)
        )
    """)

    conn.commit()
    conn.close()
def add_customer(name, phone, address):
    conn = connect()
    cur = conn.cursor()
    cur.execute(
        "INSERT INTO customers (name, phone, address) VALUES (?, ?, ?)",
        (name, phone, address),
    )
    conn.commit()
    customer_id = cur.lastrowid
    conn.close()
    return customer_id

def get_customers():
    conn = connect()
    cur = conn.cursor()
    cur.execute("SELECT id, name, phone FROM customers ORDER BY name")
    rows = cur.fetchall()
    conn.close()
    return rows


def save_measurement(customer_id, qameez, shalwar, kurta, coat):
    conn = connect()
    cur = conn.cursor()
    cur.execute(
        "INSERT INTO measurements (customer_id, qameez, shalwar, kurta, coat) "
        "VALUES (?, ?, ?, ?, ?)",
        (customer_id, qameez, shalwar, kurta, coat),
    )
    conn.commit()
    conn.close()

if __name__ == "__main__":
    create_tables()
    print("Database aur tables ban gaye!")

