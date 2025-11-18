import sqlite3
import ttkbootstrap as ttk
from ttkbootstrap.constants import *

# ---------------- DB SETUP -----------------
conn = sqlite3.connect("students.db")
cursor = conn.cursor()

cursor.execute("""
CREATE TABLE IF NOT EXISTS student(
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT,
    roll TEXT,
    course TEXT
)
""")
conn.commit()

# --------------- FUNCTIONS ------------------
def add_student():
    name = name_var.get()
    roll = roll_var.get()
    course = course_var.get()

    if name == "" or roll == "" or course == "":
        status_label.config(text="⚠ Please fill all fields", bootstyle="danger")
        return

    cursor.execute("INSERT INTO student(name, roll, course) VALUES (?, ?, ?)",
                   (name, roll, course))
    conn.commit()
    status_label.config(text="✔ Student Added Successfully", bootstyle="success")
    clear_fields()
    load_students()

def delete_student():
    selected = tree.focus()
    if not selected:
        status_label.config(text="⚠ Select a record to delete", bootstyle="warning")
        return

    values = tree.item(selected)["values"]
    cursor.execute("DELETE FROM student WHERE id=?", (values[0],))
    conn.commit()
    load_students()
    status_label.config(text="🗑 Record Deleted", bootstyle="danger")

def load_students():
    for row in tree.get_children():
        tree.delete(row)

    cursor.execute("SELECT * FROM student")
    for row in cursor.fetchall():
        tree.insert("", END, values=row)

def clear_fields():
    name_var.set("")
    roll_var.set("")
    course_var.set("")

# ------------------ UI ----------------------
app = ttk.Window(themename="cosmo")
app.title("Student Management System (3D Color GUI)")
app.geometry("700x500")

title = ttk.Label(app, text="🎓 Student Management System",
                  font=("Arial", 22, "bold"), bootstyle="info")
title.pack(pady=20)

frame = ttk.Frame(app, padding=20, bootstyle="secondary")
frame.pack(pady=10)

# Variables
name_var = ttk.StringVar()
roll_var = ttk.StringVar()
course_var = ttk.StringVar()

# Input fields
ttk.Label(frame, text="Name:", font=("Arial", 12)).grid(row=0, column=0, pady=5)
ttk.Entry(frame, textvariable=name_var, width=25).grid(row=0, column=1, pady=5)

ttk.Label(frame, text="Roll No:", font=("Arial", 12)).grid(row=1, column=0, pady=5)
ttk.Entry(frame, textvariable=roll_var, width=25).grid(row=1, column=1, pady=5)

ttk.Label(frame, text="Course:", font=("Arial", 12)).grid(row=2, column=0, pady=5)
ttk.Entry(frame, textvariable=course_var, width=25).grid(row=2, column=1, pady=5)

# Buttons
ttk.Button(frame, text="Add Student", bootstyle="success-outline",
           command=add_student).grid(row=3, column=0, columnspan=2, pady=15)

# Student Table
tree = ttk.Treeview(app, columns=("ID", "Name", "Roll", "Course"), show='headings', bootstyle="info")
tree.heading("ID", text="ID")
tree.heading("Name", text="Name")
tree.heading("Roll", text="Roll")
tree.heading("Course", text="Course")
tree.pack(fill="both", expand=True, padx=20, pady=10)

# Delete Button
ttk.Button(app, text="Delete Selected", bootstyle="danger-outline",
           command=delete_student).pack(pady=10)

# Status Label
status_label = ttk.Label(app, text="", font=("Arial", 11))
status_label.pack()

load_students()
app.mainloop()
