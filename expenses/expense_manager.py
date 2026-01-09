import sqlite3
from datetime import datetime

def create_expense_table():
    conn = sqlite3.connect("database/userdata.db")
    cur = conn.cursor()
    cur.execute("""
        CREATE TABLE IF NOT EXISTS expenses (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            username TEXT,
            amount REAL,
            category TEXT,
            note TEXT,
            date TEXT
        )
    """)
    conn.commit()
    conn.close()

def add_expense(username, amount, category, note):
    date = datetime.now().strftime("%Y-%m-%d")
    conn = sqlite3.connect("database/userdata.db")
    cur = conn.cursor()
    cur.execute("INSERT INTO expenses (username, amount, category, note, date) VALUES (?, ?, ?, ?, ?)",
                (username, amount, category, note, date))
    conn.commit()
    conn.close()

def get_expenses(username):
    conn = sqlite3.connect("database/userdata.db")
    cur = conn.cursor()
    cur.execute("SELECT amount, category, note, date FROM expenses WHERE username=? ORDER BY id DESC", (username,))
    data = cur.fetchall()
    conn.close()
    return data
