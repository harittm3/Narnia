import sqlite3

def connect():
    return sqlite3.connect("narnia.db")

def create_table():
    db = connect()
    db.execute("""
        CREATE TABLE IF NOT EXISTS users (
            username TEXT PRIMARY KEY,
            name TEXT,
            email TEXT,
            usn TEXT
        )
    """)
    db.commit()
    db.close()