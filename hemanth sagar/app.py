from flask import Flask, render_template, request, redirect
import sqlite3

app = Flask(__name__)

def create_table():
    conn = sqlite3.connect("students.db")
    conn.execute("""
        CREATE TABLE IF NOT EXISTS students (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT,
            usn TEXT,
            python INTEGER,
            java INTEGER,
            maths INTEGER,
            total INTEGER,
            average REAL,
            grade TEXT,
            result TEXT
        )
    """)
    conn.commit()
    conn.close()

@app.route("/")
def home():
    conn = sqlite3.connect("students.db")
    conn.row_factory = sqlite3.Row
    students = conn.execute(
        "SELECT * FROM students ORDER BY id DESC"
    ).fetchall()
    conn.close()
    return render_template("index.html", students=students)

@app.route("/add", methods=["POST"])
def add_student():
    name = request.form["name"]
    usn = request.form["usn"]
    python = int(request.form["python"])
    java = int(request.form["java"])
    maths = int(request.form["maths"])

    total = python + java + maths
    average = total / 3

    if min(python, java, maths) < 35:
        grade = "F"
        result = "Fail"
    elif average >= 90:
        grade = "A"
        result = "Pass"
    elif average >= 75:
        grade = "B"
        result = "Pass"
    elif average >= 60:
        grade = "C"
        result = "Pass"
    else:
        grade = "D"
        result = "Pass"

    conn = sqlite3.connect("students.db")
    conn.execute("""
        INSERT INTO students
        (name, usn, python, java, maths, total, average, grade, result)
        VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)
    """, (name, usn, python, java, maths,
          total, average, grade, result))

    conn.commit()
    conn.close()

    return redirect("/")

if __name__ == "__main__":
    create_table()
    app.run(debug=True)
    app.run(host="0.0.0.0", port=5000, debug=True)