from flask import Flask, request
import os
import sqlite3
import pickle

app = Flask(__name__)

# Create demo DB
def init_db():
    conn = sqlite3.connect("users.db")
    cur = conn.cursor()

    cur.execute("""
        CREATE TABLE IF NOT EXISTS users (
            id INTEGER PRIMARY KEY,
            name TEXT
        )
    """)

    cur.execute("DELETE FROM users")
    cur.execute("INSERT INTO users (name) VALUES ('alice')")
    cur.execute("INSERT INTO users (name) VALUES ('bob')")

    conn.commit()
    conn.close()

init_db()


# Flaw A - Command Injection
@app.route('/ping')
def ping():
    host = request.args.get('host')
    result = os.system(f"ping -n 1 {host}")   # vulnerable
    return str(result)


# Flaw B - SQL Injection
@app.route('/user')
def get_user():
    username = request.args.get('name')

    query = f"SELECT * FROM users WHERE name = '{username}'"  # vulnerable

    conn = sqlite3.connect("users.db")
    cur = conn.cursor()

    cur.execute(query)
    result = cur.fetchall()

    conn.close()

    return str(result)


# Flaw C - Insecure Deserialization
@app.route('/load', methods=['POST'])
def load_data():
    data = pickle.loads(request.data)  # vulnerable
    return str(data)


if __name__ == "__main__":
    app.run(debug=True)from flask import Flask, request
import os
import sqlite3
import pickle

app = Flask(__name__)

# Create demo DB
def init_db():
    conn = sqlite3.connect("users.db")
    cur = conn.cursor()

    cur.execute("""
        CREATE TABLE IF NOT EXISTS users (
            id INTEGER PRIMARY KEY,
            name TEXT
        )
    """)

    cur.execute("DELETE FROM users")
    cur.execute("INSERT INTO users (name) VALUES ('alice')")
    cur.execute("INSERT INTO users (name) VALUES ('bob')")

    conn.commit()
    conn.close()

init_db()


# Flaw A - Command Injection
@app.route('/ping')
def ping():
    host = request.args.get('host')
    result = os.system(f"ping -n 1 {host}")   # vulnerable
    return str(result)


# Flaw B - SQL Injection
@app.route('/user')
def get_user():
    username = request.args.get('name')

    query = f"SELECT * FROM users WHERE name = '{username}'"  # vulnerable

    conn = sqlite3.connect("users.db")
    cur = conn.cursor()

    cur.execute(query)
    result = cur.fetchall()

    conn.close()

    return str(result)


# Flaw C - Insecure Deserialization
@app.route('/load', methods=['POST'])
def load_data():
    data = pickle.loads(request.data)  # vulnerable
    return str(data)


if __name__ == "__main__":
    app.run(debug=True)