import csv
import os

FILE = "students.csv"

def create_file():
    if not os.path.exists(FILE):
        with open(FILE, "w", newline="") as f:
            writer = csv.writer(f)
            writer.writerow([
                "Name", "USN", "Python",
                "Java", "Maths", "Total",
                "Average", "Grade", "Result"
            ])

def save_student(data):
    create_file()
    with open(FILE, "a", newline="") as f:
        writer = csv.writer(f)
        writer.writerow(data)

def get_students():
    create_file()
    with open(FILE, "r", newline="") as f:
        return list(csv.DictReader(f))