import sqlite3
from datetime import datetime

def create_reminder_table():
    conn = sqlite3.connect("database/userdata.db")
    cur = conn.cursor()
    cur.execute("""
        CREATE TABLE IF NOT EXISTS reminders (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            username TEXT,
            message TEXT,
            remind_at TEXT
        )
    """)
    conn.commit()
    conn.close()

def add_reminder(username, message, remind_at):  # remind_at = "YYYY-MM-DD HH:MM"
    conn = sqlite3.connect("database/userdata.db")
    cur = conn.cursor()
    cur.execute("INSERT INTO reminders (username, message, remind_at) VALUES (?, ?, ?)", (username, message, remind_at))
    conn.commit()
    conn.close()

def get_due_reminders(username):
    now = datetime.now().strftime("%Y-%m-%d %H:%M")
    conn = sqlite3.connect("database/userdata.db")
    cur = conn.cursor()
    cur.execute("SELECT id, message FROM reminders WHERE username=? AND remind_at<=?", (username, now))
    rows = cur.fetchall()
    cur.execute("DELETE FROM reminders WHERE remind_at<=?", (now,))
    conn.commit()
    conn.close()
    return rows
