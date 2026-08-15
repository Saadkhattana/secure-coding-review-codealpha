"""
VulnBank - A deliberately vulnerable Flask application
Built ONLY for practicing Secure Coding Review (CodeAlpha Internship - Task 3)

WARNING: This app contains INTENTIONAL security vulnerabilities.
Do NOT deploy this anywhere public. Use only on your local machine for learning.
"""

from flask import Flask, request, render_template_string, redirect, session
import sqlite3
import os
import hashlib

app = Flask(__name__)

# ----------------------------------------------------------------
# VULNERABILITY #1: Hardcoded secret key (Sensitive Data Exposure)
# ----------------------------------------------------------------
app.secret_key = "super_secret_key_123"


def get_db():
    conn = sqlite3.connect("vulnbank.db")
    conn.row_factory = sqlite3.Row
    return conn


def init_db():
    conn = get_db()
    conn.execute("""
        CREATE TABLE IF NOT EXISTS users (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            username TEXT UNIQUE,
            password TEXT
        )
    """)
    # ----------------------------------------------------------------
    # VULNERABILITY #2: Plaintext password storage (Broken Authentication)
    # ----------------------------------------------------------------
    conn.execute("INSERT OR IGNORE INTO users (username, password) VALUES ('admin', 'admin123')")
    conn.execute("INSERT OR IGNORE INTO users (username, password) VALUES ('ali', 'password1')")
    conn.commit()
    conn.close()


@app.route("/")
def home():
    return """
    <h2>VulnBank Demo</h2>
    <a href='/login'>Login</a> | <a href='/search'>Search Users</a> | <a href='/ping'>Ping Tool</a>
    """


@app.route("/login", methods=["GET", "POST"])
def login():
    if request.method == "POST":
        username = request.form.get("username")
        password = request.form.get("password")

        # ----------------------------------------------------------------
        # VULNERABILITY #3: SQL Injection
        # User input is directly concatenated into the SQL query string.
        # An attacker could log in using: username = admin' -- 
        # ----------------------------------------------------------------
        conn = get_db()
        query = "SELECT * FROM users WHERE username = '" + username + "' AND password = '" + password + "'"
        cursor = conn.execute(query)
        user = cursor.fetchone()
        conn.close()

        if user:
            session["user"] = username
            return redirect("/welcome")
        else:
            return "Invalid credentials"

    return """
    <form method="POST">
        Username: <input name="username"><br>
        Password: <input name="password" type="password"><br>
        <input type="submit" value="Login">
    </form>
    """


@app.route("/welcome")
def welcome():
    user = session.get("user", "Guest")
    return f"<h2>Welcome, {user}!</h2>"


@app.route("/search")
def search():
    query = request.args.get("q", "")

    # ----------------------------------------------------------------
    # VULNERABILITY #4: Cross-Site Scripting (XSS)
    # User input is rendered back into HTML without escaping.
    # Try: /search?q=<script>alert(1)</script>
    # ----------------------------------------------------------------
    template = """
    <form>
        <input name="q" placeholder="Search users...">
        <input type="submit" value="Search">
    </form>
    <p>You searched for: """ + query + """</p>
    """
    return render_template_string(template)


@app.route("/ping")
def ping():
    host = request.args.get("host", "127.0.0.1")

    # ----------------------------------------------------------------
    # VULNERABILITY #5: Command Injection
    # User input is passed directly into an OS shell command.
    # Try: /ping?host=127.0.0.1 ; ls
    # ----------------------------------------------------------------
    result = os.popen("ping -n 1 " + host).read()
    return f"<pre>{result}</pre>"


@app.route("/hash-demo")
def hash_demo():
    # ----------------------------------------------------------------
    # VULNERABILITY #6: Weak cryptographic hash (MD5) used for "security"
    # ----------------------------------------------------------------
    pw = "password123"
    hashed = hashlib.md5(pw.encode()).hexdigest()
    return f"MD5 hash of password: {hashed}"


if __name__ == "__main__":
    init_db()
    # ----------------------------------------------------------------
    # VULNERABILITY #7: Debug mode enabled (Security Misconfiguration)
    # In production, debug=True exposes a remote code execution console.
    # ----------------------------------------------------------------
    app.run(debug=True, host="0.0.0.0", port=5000)
