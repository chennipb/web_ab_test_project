from flask import Flask, render_template, session, redirect, url_for, request
from flask_session import Session
import random, csv, os, datetime

app = Flask(__name__)
app.secret_key = "secret123"
app.config["SESSION_TYPE"] = "filesystem"
Session(app)

@app.route("/")
def intro():
    return render_template("intro.html")

@app.route("/login", methods=["GET", "POST"])
def login():
    if request.method == "POST":
        username = request.form["username"]
        session["username"] = username

        # Assign A or B once per session
        if "version" not in session:
            session["version"] = "A" if random.random() < 0.5 else "B"

        return redirect(url_for("home"))
    return render_template("login.html")

@app.route("/home")
def home():
    if "username" not in session:
        return redirect(url_for("login"))

    if session["version"] == "A":
        return render_template("home_a.html", username=session["username"])
    else:
        return render_template("home_b.html", username=session["username"])

@app.route("/track_click", methods=["POST"])
def track_click():
    username = session.get("username", "guest")
    version = session.get("version", "unknown")
    ip = request.remote_addr
    timestamp = datetime.datetime.now().isoformat()

    file_exists = os.path.isfile("metrics.csv")
    with open("metrics.csv", mode="a", newline="") as file:
        writer = csv.writer(file)
        if not file_exists:
            writer.writerow(["Username", "Version", "IP", "Timestamp"])
        writer.writerow([username, version, ip, timestamp])

    return "OK"

if __name__ == "__main__":
    app.run(debug=True)
