import sqlite3

DB_NAME = 'accounts.db'

def init_db():
    with sqlite3.connect(DB_NAME) as conn:
        c = conn.cursor()
        c.execute('''CREATE TABLE IF NOT EXISTS users(
            username TEXT PRIMARY KEY,
            pin TEXT,
            balance INTEGER
        )''')
        c.execute('''CREATE TABLE IF NOT EXISTS transactions(
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            username TEXT,
            type TEXT,
            amount INTEGER,
            target TEXT,
            info TEXT
        )''')
        conn.commit()

def create_user(username, pin):
    with sqlite3.connect(DB_NAME) as conn:
        c = conn.cursor()
        c.execute("INSERT INTO users VALUES (?, ?, 0)", (username, pin))
        conn.commit()

def get_user(username):
    with sqlite3.connect(DB_NAME) as conn:
        c = conn.cursor()
        c.execute("SELECT pin, balance FROM users WHERE username=?", (username,))
        return c.fetchone()

def update_balance(username, delta):
    with sqlite3.connect(DB_NAME) as conn:
        c = conn.cursor()
        c.execute("UPDATE users SET balance=balance+? WHERE username=?", (delta, username))
        conn.commit()

def add_transaction(uname, typ, amt, tgt='', info=''):
    with sqlite3.connect(DB_NAME) as conn:
        c = conn.cursor()
        c.execute("INSERT INTO transactions(username,type,amount,target,info) VALUES (?, ?, ?, ?, ?)",
                  (uname, typ, amt, tgt, info))
        conn.commit()

def get_history(username):
    with sqlite3.connect(DB_NAME) as conn:
        c = conn.cursor()
        c.execute("SELECT type, amount, target, info FROM transactions WHERE username=? ORDER BY id DESC", (username,))
        return c.fetchall()
