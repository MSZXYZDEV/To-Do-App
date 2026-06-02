import sqlite3

DB_NAME = 'todo.db'

def connect():
    return sqlite3.connect(DB_NAME)

def create_table():
    conn = connect()
    cursor = conn.cursor()

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS tasks (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        task TEXT NOT NULL,
        timetoend TEXT,
        priorityType TEXT CHECK(priorityType IN ('HARD', 'MEDIUM', 'SMALL')) NOT NULL,
        specialGroup TEXT
    )
    """)
    conn.commit()
    conn.close()
