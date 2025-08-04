from flask import Flask, render_template, request, redirect, session, url_for
import sqlite3

app = Flask(__name__)
app.secret_key = "merttech_secret"

def init_db():
    with sqlite3.connect("users.db") as conn:
        c = conn.cursor()
        c.execute("""CREATE TABLE IF NOT EXISTS users (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            username TEXT UNIQUE NOT NULL,
            password TEXT NOT NULL
        )""")
        c.execute("""CREATE TABLE IF NOT EXISTS places (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL,
            category TEXT,
            lat REAL,
            lon REAL
        )""")
        # Sabit veriler
        c.execute("SELECT COUNT(*) FROM places")
        if c.fetchone()[0] == 0:
            places = [
                ('Burger King', 'Yeme İçme', 37.8606, 27.2616),
                ('Starbucks', 'Yeme İçme', 37.8602, 27.2633),
                ('Kuşadası AVM', 'Alışveriş', 37.8598, 27.2609),
                ('Mert Kafe', 'Yeme İçme', 37.8615, 27.2622)
            ]
            c.executemany("INSERT INTO places (name, category, lat, lon) VALUES (?, ?, ?, ?)", places)
        conn.commit()

@app.route("/")
def index():
    if "user" in session:
        with sqlite3.connect("users.db") as conn:
            c = conn.cursor()
            c.execute("SELECT name, category, lat, lon FROM places")
            places = c.fetchall()
        return render_template("home.html", places=places)
    return redirect(url_for("login"))

@app.route("/login", methods=["GET", "POST"])
def login():
    if request.method == "POST":
        username = request.form["username"]
        password = request.form["password"]
        with sqlite3.connect("users.db") as conn:
            c = conn.cursor()
            c.execute("SELECT * FROM users WHERE username=? AND password=?", (username, password))
            user = c.fetchone()
            if user:
                session["user"] = username
                return redirect(url_for("index"))
        return "Hatalı giriş"
    return render_template("login.html")

@app.route("/register", methods=["GET", "POST"])
def register():
    if request.method == "POST":
        username = request.form["username"]
        password = request.form["password"]
        with sqlite3.connect("users.db") as conn:
            c = conn.cursor()
            try:
                c.execute("INSERT INTO users (username, password) VALUES (?, ?)", (username, password))
                conn.commit()
                return redirect(url_for("login"))
            except:
                return "Kullanıcı adı mevcut"
    return render_template("register.html")

@app.route("/logout")
def logout():
    session.pop("user", None)
    return redirect(url_for("login"))

if __name__ == "__main__":
    init_db()
    app.run(debug=True)