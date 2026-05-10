import sqlite3

def get_connection():
    return sqlite3.connect("tasks.db")


def init_db():
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS tasks (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        subject TEXT,
        sender TEXT,
        date TEXT,
        priority TEXT,
        status TEXT,
        summary TEXT
    )
    """)

    conn.commit()
    conn.close()