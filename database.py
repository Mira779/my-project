import sqlite3

DB_NAME = "accounting.db"

def connect():
    return sqlite3.connect(DB_NAME)

def init_db():
    conn = connect()
    cursor = conn.cursor()

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS
transactions(
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        type TXET NOT NULL,
        amount REAL NOT NULL,
        description TEXT,
        date TEXT NOT NULL           
    )
    """)
    conn.commit()
    conn.close()

if __name__ == "__main__":
    init_db()
    print("Database and table created successfully!")
    