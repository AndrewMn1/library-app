import sqlite3

def connect():
    return sqlite3.connect("db/library.db")

def create_tables():
    conn = connect()
    cursor = conn.cursor()

    cursor.execute("""CREATE TABLE IF NOT EXISTS books (id INTEGER PRIMARY KEY AUTOINCREMENT, title TEXT NOT NULL, author TEXT NOT NULL, pages INTEGER)""")

    conn.commit()
    conn.close()