from tkinter import *
from tkinter import messagebox
from tkinter import ttk
import sqlite3
import student_page
  

conn = sqlite3.connect("student.db")
cursor = conn.cursor()

cursor.execute("""
CREATE TABLE IF NOT EXISTS students(
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT,
    roll TEXT,
    age INTEGER,
    gender TEXT,
    state TEXT,
    course TEXT,
    mobile TEXT,
    email TEXT,
    address TEXT
)
""")

conn.commit()
conn.close()

root = Tk()
root.title("Student Management System")
root.geometry("500x700")
root.resizable(False, False)

Label(
    root,
    text="Student Login",
    font=("Arial", 20, "bold")
).pack(pady=20)

Label(root, text="Username").pack()

Username = Entry(root, width=30)
Username.pack(pady=5)

Label(root, text="Password").pack()

Password = Entry(root, show="*", width=30)
Password.pack(pady=5)


def login():
    if Username.get() == "admin" and Password.get() == "1234":
        messagebox.showinfo("Success", "Login Successful")
        root.withdraw()
        student_page.open_student_page()
    else:
        messagebox.showerror("Error", "Invalid Username or Password")


Button(
    root,
    text="Login",
    command=login,
    width=15
).pack(pady=15)

root.mainloop()