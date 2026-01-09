import sqlite3

def create_notes_table():
    conn = sqlite3.connect("database/userdata.db")
    cur = conn.cursor()
    cur.execute("""
        CREATE TABLE IF NOT EXISTS notes (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            username TEXT,
            title TEXT,
            content TEXT
        )
    """)
    conn.commit()
    conn.close()

def add_note(username, title, content):
    conn = sqlite3.connect("database/userdata.db")
    cur = conn.cursor()
    cur.execute("INSERT INTO notes (username, title, content) VALUES (?, ?, ?)", (username, title, content))
    conn.commit()
    conn.close()

def get_notes(username):
    conn = sqlite3.connect("database/userdata.db")
    cur = conn.cursor()
    cur.execute("SELECT id, title, content FROM notes WHERE username=?", (username,))
    notes = cur.fetchall()
    conn.close()
    return notes

def delete_note(note_id):
    conn = sqlite3.connect("database/userdata.db")
    cur = conn.cursor()
    cur.execute("DELETE FROM notes WHERE id=?", (note_id,))
    conn.commit()
    conn.close()
