import sqlite3

def create_task_table():
    conn = sqlite3.connect("database/userdata.db")
    cur = conn.cursor()
    cur.execute("""
        CREATE TABLE IF NOT EXISTS tasks (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            username TEXT,
            task TEXT,
            completed BOOLEAN
        )
    """)
    conn.commit()
    conn.close()

def add_task(username, task):
    conn = sqlite3.connect("database/userdata.db")
    cur = conn.cursor()
    cur.execute("INSERT INTO tasks (username, task, completed) VALUES (?, ?, ?)", (username, task, False))
    conn.commit()
    conn.close()

def get_tasks(username):
    conn = sqlite3.connect("database/userdata.db")
    cur = conn.cursor()
    cur.execute("SELECT id, task, completed FROM tasks WHERE username=?", (username,))
    rows = cur.fetchall()
    conn.close()
    return rows

def toggle_task_completion(task_id):
    conn = sqlite3.connect("database/userdata.db")
    cur = conn.cursor()
    cur.execute("UPDATE tasks SET completed = NOT completed WHERE id = ?", (task_id,))
    conn.commit()
    conn.close()

def delete_task(task_id):
    conn = sqlite3.connect("database/userdata.db")
    cur = conn.cursor()
    cur.execute("DELETE FROM tasks WHERE id = ?", (task_id,))
    conn.commit()
    conn.close()
