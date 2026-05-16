import sqlite3

DB_NAME = "clean_data.db"

def create_connection():
    return sqlite3.connect(DB_NAME)

def create_table():
    conn = create_connection()
    cursor = conn.cursor()

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS customers(
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        name TEXT,
        email TEXT UNIQUE,
        phone TEXT
    )
    """)

    conn.commit()
    conn.close()

def insert_record(name, email, phone):
    conn = create_connection()
    cursor = conn.cursor()

    try:
        cursor.execute(
            "INSERT INTO customers(name,email,phone) VALUES (?,?,?)",
            (name, email, phone)
        )
        conn.commit()
        print(f"✅ Added: {name}")
    except:
        print(f"⚠ Duplicate prevented for {email}")

    conn.close()

def fetch_all_records():
    conn = create_connection()
    cursor = conn.cursor()

    cursor.execute("SELECT name,email,phone FROM customers")
    rows = cursor.fetchall()

    conn.close()
    return rows