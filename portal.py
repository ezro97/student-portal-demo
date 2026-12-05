"""Student Portal - secured version."""
import hmac
import os
import sqlite3
from flask import Flask, abort, render_template, request

portal = Flask(__name__)

# FIX 1: the token now comes from an environment variable, not from the code
ADMIN_TOKEN = os.environ.get("ADMIN_TOKEN")
DATABASE = os.path.join(os.path.dirname(os.path.abspath(__file__)), "students.db")


def get_db():
    db = sqlite3.connect(DATABASE)
    db.row_factory = sqlite3.Row
    return db


@portal.route("/")
def home():
    return render_template("index.html")


@portal.route("/students")
def all_students():
    db = get_db()
    rows = db.execute("SELECT * FROM students ORDER BY roll_no").fetchall()
    db.close()
    return render_template("students.html", students=rows)


@portal.route("/student")
def find_student():
    roll_no = request.args.get("roll", "").strip()
    db = get_db()
    # FIX 2: parameterized query - input is treated only as data
    sql = "SELECT * FROM students WHERE roll_no = ?"
    rows = db.execute(sql, (roll_no,)).fetchall()
    db.close()
    return render_template("student.html", roll=roll_no, students=rows)


@portal.route("/admin")
def admin():
    token = request.headers.get("X-Admin-Token", "")
    if not ADMIN_TOKEN or not hmac.compare_digest(token, ADMIN_TOKEN):
        abort(403)
    db = get_db()
    total = db.execute("SELECT COUNT(*) FROM students").fetchone()[0]
    db.close()
    return {"total_students": total}


@portal.errorhandler(403)
def forbidden(error):
    return render_template("error.html", code=403, message="You do not have access to this page."), 403


@portal.errorhandler(404)
def not_found(error):
    return render_template("error.html", code=404, message="This page does not exist."), 404


if __name__ == "__main__":
    if not os.path.exists(DATABASE):
        from setup_db import create_database
        create_database()
    # FIX 3: debug mode switched off
    portal.run(debug=False)
