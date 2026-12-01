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
def add_order(customer_id, cloth_type, rate, advance):
    balance = rate - advance
    conn = connect()
    cur = conn.cursor()
    cur.execute(
        "INSERT INTO orders (customer_id, cloth_type, rate, advance, balance, status) "
        "VALUES (?, ?, ?, ?, ?, 'pending')",
        (customer_id, cloth_type, rate, advance, balance),
    )
    conn.commit()
    conn.close()
def get_orders():
    conn = connect()
    cur = conn.cursor()
    cur.execute("""
        SELECT orders.id, customers.name, customers.phone,
               orders.cloth_type, orders.rate, orders.advance,
               orders.balance, orders.status
        FROM orders
        JOIN customers ON orders.customer_id = customers.id
        ORDER BY orders.id DESC
    """)
    rows = cur.fetchall()
    conn.close()
    return rows


def update_status(order_id, status):
    conn = connect()
    cur = conn.cursor()
    cur.execute("UPDATE orders SET status = ? WHERE id = ?", (status, order_id))
    conn.commit()
    conn.close()
def search_customers(text):
    conn = connect()
    cur = conn.cursor()
    like = f"%{text}%"
    cur.execute(
        "SELECT id, name, phone, address FROM customers "
        "WHERE name LIKE ? OR phone LIKE ? ORDER BY name",
        (like, like),
    )
    rows = cur.fetchall()
    conn.close()
    return rows


def get_customer_measurement(customer_id):
    conn = connect()
    cur = conn.cursor()
    cur.execute(
        "SELECT qameez, shalwar, kurta, coat FROM measurements "
        "WHERE customer_id = ? ORDER BY id DESC LIMIT 1",
        (customer_id,),
    )
    row = cur.fetchone()
    conn.close()
    return row


def get_customer_orders(customer_id):
    conn = connect()
    cur = conn.cursor()
    cur.execute(
        "SELECT id, cloth_type, rate, advance, balance, status "
        "FROM orders WHERE customer_id = ? ORDER BY id DESC",
        (customer_id,),
    )
    rows = cur.fetchall()
    conn.close()
    return rows

if __name__ == "__main__":
    create_tables()
    print("Database aur tables ban gaye!")

