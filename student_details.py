import tkinter as tk
from tkinter import messagebox
import sqlite3


conn = sqlite3.connect("students.db")
cursor = conn.cursor()
cursor.execute("""
CREATE TABLE IF NOT EXISTS students (
    id INTEGER PRIMARY KEY,
    name TEXT,
    course TEXT,
    marks INTEGER
)
""")
conn.commit()


def add_student():
    if id_entry.get() == "" or name_entry.get() == "" or course_entry.get() == "" or marks_entry.get() == "":
        messagebox.showerror("Error", "All fields required")
        return
    cursor.execute("INSERT INTO students VALUES (?,?,?,?)",
                   (id_entry.get(), name_entry.get(), course_entry.get(), marks_entry.get()))
    conn.commit()
    clear_fields()
    fetch_students()
    messagebox.showinfo("Success", "Student Added")


def fetch_students():
    listbox.delete(0, tk.END)
    cursor.execute("SELECT * FROM students")
    for row in cursor.fetchall():
        listbox.insert(tk.END, f"{row[0]} - {row[1]} - {row[2]} - {row[3]}")


def delete_student():
    selected = listbox.curselection()
    if not selected:
        messagebox.showerror("Error", "Please select a student to delete")
        return
    index = selected[0]
    item = listbox.get(index)
    student_id = item.split(" - ")[0]
    cursor.execute("DELETE FROM students WHERE id=?", (student_id,))
    conn.commit()
    fetch_students()


def clear_fields():
    id_entry.delete(0, tk.END)
    name_entry.delete(0, tk.END)
    course_entry.delete(0, tk.END)
    marks_entry.delete(0, tk.END)


root = tk.Tk()
root.title("Student Details Management System")
root.geometry("500x450")

tk.Label(root, text="Student ID").place(x=30, y=30)
tk.Label(root, text="Name").place(x=30, y=70)
tk.Label(root, text="Course").place(x=30, y=110)
tk.Label(root, text="Marks").place(x=30, y=150)

id_entry = tk.Entry(root)
name_entry = tk.Entry(root)
course_entry = tk.Entry(root)
marks_entry = tk.Entry(root)

id_entry.place(x=120, y=30)
name_entry.place(x=120, y=70)
course_entry.place(x=120, y=110)
marks_entry.place(x=120, y=150)

tk.Button(root, text="Add Student", command=add_student).place(x=50, y=190)
tk.Button(root, text="Delete Student", command=delete_student).place(x=180, y=190)
tk.Button(root, text="Clear", command=clear_fields).place(x=330, y=190)

listbox = tk.Listbox(root, width=60)
listbox.place(x=30, y=240)

fetch_students()
root.mainloop()