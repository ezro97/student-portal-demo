"""Creates the sample database (students.db) used by the Student Portal.

The records are made-up sample data. Run this file again at any time to reset
the database: python setup_db.py
"""
import os
import sqlite3

DATABASE = os.path.join(os.path.dirname(os.path.abspath(__file__)), "students.db")

SAMPLE_STUDENTS = [
    ("23P-0001", "Sample Student", "BS Computer Science", 5),
    ("23P-0002", "Ayesha Khan", "BS Computer Science", 5),
    ("23P-0003", "Bilal Ahmed", "BS Software Engineering", 5),
    ("23P-0004", "Hira Noor", "BS Cyber Security", 5),
    ("23P-0005", "Usman Tariq", "BS Data Science", 3),
]


def create_database(path=DATABASE):
    db = sqlite3.connect(path)
    db.execute("DROP TABLE IF EXISTS students")
    db.execute(
        "CREATE TABLE students ("
        "roll_no TEXT PRIMARY KEY, "
        "name TEXT NOT NULL, "
        "program TEXT NOT NULL, "
        "semester INTEGER NOT NULL)"
    )
    db.executemany("INSERT INTO students VALUES (?, ?, ?, ?)", SAMPLE_STUDENTS)
    db.commit()
    db.close()


if __name__ == "__main__":
    create_database()
    print("students.db created with", len(SAMPLE_STUDENTS), "sample students")
