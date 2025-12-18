import sqlite3
from datetime import datetime, timedelta

DB_FILE = "users.db"

def init_db():
    conn = sqlite3.connect(DB_FILE)
    c = conn.cursor()
    c.execute("""CREATE TABLE IF NOT EXISTS users (
        id INTEGER PRIMARY KEY,
        name TEXT,
        points INTEGER DEFAULT 0,
        last_daily TEXT
    )""")
    conn.commit()
    conn.close()

def add_user(user_id, name):
    conn = sqlite3.connect(DB_FILE)
    c = conn.cursor()
    c.execute("INSERT OR IGNORE INTO users (id, name) VALUES (?, ?)", (user_id, name))
    conn.commit()
    conn.close()

def get_user(user_id):
    conn = sqlite3.connect(DB_FILE)
    c = conn.cursor()
    c.execute("SELECT * FROM users WHERE id=?", (user_id,))
    row = c.fetchone()
    conn.close()
    if row:
        return {"id": row[0], "name": row[1], "points": row[2], "last_daily": row[3]}
    return None

def update_points(user_id, points):
    conn = sqlite3.connect(DB_FILE)
    c = conn.cursor()
    c.execute("UPDATE users SET points=points+? WHERE id=?", (points, user_id))
    conn.commit()
    conn.close()

def update_last_daily(user_id):
    conn = sqlite3.connect(DB_FILE)
    c = conn.cursor()
    c.execute("UPDATE users SET last_daily=? WHERE id=?", (datetime.now().strftime("%Y-%m-%d"), user_id))
    conn.commit()
    conn.close()

def eligible_daily(user_id):
    user = get_user(user_id)
    if user["last_daily"] is None:
        return True
    last = datetime.strptime(user["last_daily"], "%Y-%m-%d")
    return last.date() < datetime.now().date()

def top_users(limit=5):
    conn = sqlite3.connect(DB_FILE)
    c = conn.cursor()
    c.execute("SELECT name, points FROM users ORDER BY points DESC LIMIT ?", (limit,))
    rows = c.fetchall()
    conn.close()
    return rows

def get_all_users():
    conn = sqlite3.connect(DB_FILE)
    c = conn.cursor()
    c.execute("SELECT id, name, points, last_daily FROM users")
    rows = c.fetchall()
    conn.close()
    return [{"id": row[0], "name": row[1], "points": row[2], "last_daily": row[3]} for row in rows]
