# Optional helper: creates a small local database to run the portal
import sqlite3
db = sqlite3.connect("students.db")
db.execute("CREATE TABLE IF NOT EXISTS students (roll_no TEXT, name TEXT)")
db.execute("INSERT INTO students VALUES ('23P-0001', 'Sample Student')")
db.commit()
print("students.db created")
