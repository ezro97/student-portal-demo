"""Student Portal - a tiny web service used for our DevSecOps demo.

This first version is intentionally insecure so the pipeline can catch it.
"""
import sqlite3
from flask import Flask, request

portal = Flask(__name__)

# PROBLEM 1: a secret token is written directly in the source code
ADMIN_TOKEN = "q7Zr4TmX9bLw2KpV8sNd5HcY3eFj6GuA"


@portal.route("/student")
def find_student():
    roll_no = request.args.get("roll")
    db = sqlite3.connect("students.db")
    # PROBLEM 2: user input is joined straight into the SQL query
    sql = "SELECT * FROM students WHERE roll_no = '" + roll_no + "'"
    return str(db.execute(sql).fetchall())


if __name__ == "__main__":
    # PROBLEM 3: debug mode is switched on
    portal.run(debug=True)
