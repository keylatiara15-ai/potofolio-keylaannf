from flask import Flask, render_template
import sqlite3

app = Flask(__name__)

def get_db():
    conn = sqlite3.connect("database.db")
    conn.row_factory = sqlite3.Row
    return conn


@app.route("/")
def home():
    return render_template("home.html")


@app.route("/cv")
def cv():
    return render_template("cv.html")


@app.route("/pencapaian")
def pencapaian():
    db = get_db()
    data = db.execute("SELECT * FROM pencapaian").fetchall()
    db.close()
    return render_template("pencapaian.html", data=data)


if __name__ == "__main__":
    app.run(debug=True)