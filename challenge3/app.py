from flask import Flask, request
import subprocess
import sqlite3
import json
import re

app = Flask(__name__)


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
    cur.execute("INSERT INTO users (name) VALUES (?)", ("alice",))
    cur.execute("INSERT INTO users (name) VALUES (?)", ("bob",))

    conn.commit()
    conn.close()


init_db()


# Fixed A - Command Injection
@app.route("/ping")
def ping():
    host = request.args.get("host", "")

    # Allow only letters, numbers, dots and hyphens
    if not re.fullmatch(r"[A-Za-z0-9.-]+", host):
        return "Invalid host", 400

    result = subprocess.run(
        ["ping", "-n", "1", host],
        capture_output=True,
        text=True,
        shell=False
    )

    return result.stdout


# Fixed B - SQL Injection
@app.route("/user")
def get_user():
    username = request.args.get("name", "")

    conn = sqlite3.connect("users.db")
    cur = conn.cursor()

    cur.execute(
        "SELECT * FROM users WHERE name = ?",
        (username,)
    )

    rows = cur.fetchall()
    conn.close()

    return str(rows)


# Fixed C - Insecure Deserialization
@app.route("/load", methods=["POST"])
def load_data():
    try:
        data = json.loads(request.data.decode("utf-8"))
        return str(data)
    except json.JSONDecodeError:
        return "Invalid JSON", 400


if __name__ == "__main__":
    app.run(debug=False)