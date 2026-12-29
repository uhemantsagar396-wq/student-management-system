import tkinter as tk
from tkinter import messagebox, ttk

from database import save_student, get_students
from analysis import calculate_result


def calculate():
    try:
        name = name_entry.get().strip()
        usn = usn_entry.get().strip()

        if not name or not usn:
            messagebox.showerror("Error", "Enter student name and USN")
            return

        marks = [
            int(python_entry.get()),
            int(java_entry.get()),
            int(maths_entry.get())
        ]

        if any(mark < 0 or mark > 100 for mark in marks):
            messagebox.showerror("Error", "Marks must be between 0 and 100")
            return

        total, average, grade, result = calculate_result(marks)

        save_student([
            name, usn, *marks, total,
            round(average, 2), grade, result
        ])

        result_label.config(
            text=f"Total: {total}/300\n"
                 f"Average: {average:.2f}%\n"
                 f"Grade: {grade}\n"
                 f"Result: {result}"
        )

        messagebox.showinfo("Success", "Student details saved!")

    except ValueError:
        messagebox.showerror("Error", "Enter valid marks in all subjects")


def show_students():
    for item in table.get_children():
        table.delete(item)

    for student in get_students():
        table.insert("", "end", values=(
            student["Name"],
            student["USN"],
            student["Total"],
            student["Average"],
            student["Grade"],
            student["Result"]
        ))


root = tk.Tk()
root.title("CSV Student Marks Analyzer")
root.geometry("850x650")
root.configure(bg="#eaf2f8")

title = tk.Label(
    root,
    text="CSV STUDENT MARKS ANALYZER",
    font=("Arial", 20, "bold"),
    bg="#17365d",
    fg="white",
    pady=15
)
title.pack(fill="x")

form = tk.Frame(root, bg="#eaf2f8")
form.pack(pady=15)

fields = [
    ("Student Name", "name"),
    ("USN", "usn"),
    ("Python Marks", "python"),
    ("Java Marks", "java"),
    ("Maths Marks", "maths")
]

entries = {}

for i, (label, key) in enumerate(fields):
    tk.Label(
        form, text=label, font=("Arial", 12),
        bg="#eaf2f8"
    ).grid(row=i, column=0, padx=15, pady=7, sticky="w")

    entry = tk.Entry(form, font=("Arial", 12), width=25)
    entry.grid(row=i, column=1, padx=15, pady=7)
    entries[key] = entry

name_entry = entries["name"]
usn_entry = entries["usn"]
python_entry = entries["python"]
java_entry = entries["java"]
maths_entry = entries["maths"]

tk.Button(
    root, text="Calculate & Save",
    command=calculate, bg="#2874a6",
    fg="white", font=("Arial", 12, "bold"),
    padx=15, pady=8
).pack(pady=8)

tk.Button(
    root, text="View All Students",
    command=show_students, bg="#239b56",
    fg="white", font=("Arial", 12, "bold"),
    padx=15, pady=8
).pack(pady=5)

result_label = tk.Label(
    root, text="Your Result Will Appear Here",
    font=("Arial", 13, "bold"),
    bg="white", fg="#17365d",
    padx=20, pady=12
)
result_label.pack(pady=10)

columns = ("Name", "USN", "Total", "Average", "Grade", "Result")

table = ttk.Treeview(
    root, columns=columns, show="headings", height=8
)

for col in columns:
    table.heading(col, text=col)
    table.column(col, width=110)

table.pack(padx=10, pady=10, fill="x")

root.mainloop()
