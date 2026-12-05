"""Student Portal - secured version."""
import os
import sqlite3
from flask import Flask, request

portal = Flask(__name__)

# FIX 1: the token now comes from an environment variable, not from the code
ADMIN_TOKEN = os.environ.get("ADMIN_TOKEN")


@portal.route("/student")
def find_student():
    roll_no = request.args.get("roll")
    db = sqlite3.connect("students.db")
    # FIX 2: parameterized query - input is treated only as data
    sql = "SELECT * FROM students WHERE roll_no = ?"
    return str(db.execute(sql, (roll_no,)).fetchall())


if __name__ == "__main__":
    # FIX 3: debug mode switched off
    portal.run(debug=False)
