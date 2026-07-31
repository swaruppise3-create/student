from tkinter import *
from tkinter import messagebox
from tkinter import ttk
import sqlite3
  

def open_student_page():
    print("Student page opened")
    root = Toplevel()
    print("Window created")
    root.title("Student Management System")
    root.geometry("500x900")
    root.state("zoomed")

    Label(root, text="Welcome",
          font=("Arial", 20, "bold")).pack(pady=20)

    Label(root,text="Name").pack()

    name = Entry(root)
    name.pack()

    Label(root,text="roll").pack()

    roll = Entry(root)
    roll.pack()

    Label(root,text="age").pack()

    age = Entry(root)
    age.pack()

    Label(root,text="Gender").pack()

    gender = Entry(root)
    gender.pack()

    Label(root,text="State").pack()
    state =ttk.Combobox(root)
    state["values"] = (
    "Maharashtra",
    "Madhya Pradesh",
    "Uttar Pradesh",
    "Gujarat",
    "Karnataka",
    "Goa"
)
    state.pack()

    Label(root,text="Course").pack()

    course = Entry(root)
    course.pack()

    Label(root,text="Mobile").pack()

    mobile = Entry(root)
    mobile.pack()

    Label(root,text="Email").pack()

    email = Entry(root)
    email.pack()

    Label(root,text="Address").pack()

    address = Entry(root)
    address.pack()


    def save():

      conn = sqlite3.connect("student.db")   
      cursor = conn.cursor()

      cursor.execute ("""

   INSERT INTO students

 (name, roll, age, gender, state, course, mobile, email, address)

  VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)""",(

name.get(),

 roll.get(),

 age.get(),

 gender.get(),

 state.get(),

 course.get(),

 mobile.get(),

 email.get(),

 address.get()

))
      conn.commit()
      conn.close()


      messagebox.showinfo ("Success", "Student Data Saved Successfully")

    def clear():

     name.delete(0, END)
     roll.delete(0, END)
     age.delete(0, END)
     gender.delete(0, END)
     state.set("")
     course.delete(0, END)
     mobile.delete(0, END)
     email.delete(0, END)
     address.delete(0, END) 
    
    def view_students():

     view_window = Toplevel(root)
     view_window.title("All Students")
     view_window.geometry("800x400")

     conn = sqlite3.connect("student.db")
     cursor = conn.cursor()

     cursor.execute("SELECT * FROM students")
     rows = cursor.fetchall()

     table = ttk.Treeview(view_window)

     table["show"]= "headings"
  
     table["columns"] = (
        "ID",
        "Name",
        "Roll",
        "Age",
        "Gender",
        "State",
        "Course",
        "Mobile",
        "Email",
        "Address"
    )
     conn.close()

    
     table.column("#0", width=0, stretch=NO)

     for col in table["columns"]:
        table.heading(col, text=col)
        table.column(col, width=120)

     for row in rows:
        table.insert("", END, values=row)

     table.pack(fill=BOTH, expand=True)
    def search_student():
     
             conn = sqlite3.connect("student.db")
             cursor = conn.cursor()
     
             cursor.execute(
             "SELECT * FROM students WHERE roll=?",
            (search_roll.get(),)
            )
     
             student = cursor.fetchone()
     
             conn.close()
     
             if student:
                messagebox.showinfo(
                  "Student Found",
                   f"Name: {student[1]}\n"
                   f"Roll: {student[2]}\n"
                   f"Age: {student[3]}\n"
                   f"Gender: {student[4]}\n"
                   f"State: {student[5]}\n"
                   f"Course: {student[6]}\n"
                   f"Mobile: {student[7]}\n"
                   f"Email: {student[8]}\n"
                   f"Address: {student[9]}"
                 )
             else:
                   messagebox.showerror("Error", "Student Not Found")
     
             print("Creating Search Button")
             Button(root,text="Search Student",
             command=search_student).pack(pady=10)

    def update_student():
      
              conn = sqlite3.connect("student.db")
              cursor = conn.cursor()
      
              cursor.execute("""
              UPDATE students
            SET
              name=?,
              age=?,
              gender=?,
              state=?,
              course=?,
              mobile=?,
              email=?,
              address=?
           WHERE roll=?
           """, (
      
              name.get(),
              age.get(),
              gender.get(),
              state.get(),
              course.get(),
              mobile.get(),
              email.get(),
              address.get(),
              roll.get()
      
          ))
      
              conn.commit()
              conn.close()
      
              messagebox.showinfo("Success", "Student Updated Successfully")  


    def delete_student():
      
           conn = sqlite3.connect("student.db")
           cursor = conn.cursor()
      
           cursor.execute(
              "DELETE FROM students WHERE roll=?",
              (roll.get(),)
            )
      
           conn.commit()
           conn.close()
      
           messagebox.showinfo("Success", "Student Deleted Successfully")     
      
           root.resizable(True,True)
           print(root.winfo_children())
      
    

    Button(root,text="Save Student",
    command=save).pack(pady=10)

    Button(root,text= "View All Student",
    command=view_students).pack(pady=10)

    print("Reached after View Button")

    print("Creating Roll Lable")
    Label(root,text="Enter Roll No").pack()

    search_roll = Entry(root)
    search_roll.pack()

    print("search_student function loaded")

    Button(root,
       text="Update Student",
       command=update_student).pack(pady=10)

    Button(root,
       text="Delete Student",
       command=delete_student).pack(pady=10)

    Button(root,
       text="Clear Form",
       command=clear).pack(pady=10)

    Button(root,
       text="Exit",
       command=root.destroy).pack(pady=10)

    root.mainloop()