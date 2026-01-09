import sqlite3
import hashlib

def login_user(username, password):
    hashed_password = hashlib.sha256(password.encode()).hexdigest()
    conn = sqlite3.connect("database/userdata.db")
    cur = conn.cursor()
    
    cur.execute("SELECT * FROM users WHERE username=? AND password=?", (username, hashed_password))
    result = cur.fetchone()
    conn.close()
    return result is not None
