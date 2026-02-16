import tkinter as tk
from tkinter import messagebox
import mysql.connector
from mysql.connector import Error

# ---------------- DATABASE CONNECTION ----------------
def connect_db():
    try:
        db = mysql.connector.connect(
            host="localhost",
            user="root",          
            password="",          
            database="ai_project",
            port=3306
        )
        return db
    except Error as e:
        messagebox.showerror("Database Error", str(e))
        return None

# ---------------- MAIN WINDOW ----------------
root = tk.Tk()
root.title("Group Project System")
root.geometry("400x350")

# ---------------- FRAMES ----------------
frame_register = tk.Frame(root)
frame_crud = tk.Frame(root)

for frame in (frame_register, frame_crud):
    frame.place(x=0, y=0, width=400, height=350)

# ---------------- PAGE 1: GROUP MEMBER REGISTRATION ----------------
tk.Label(frame_register, text="Group Member Registration", font=("Arial", 14)).pack(pady=10)

tk.Label(frame_register, text="Member Name").pack()
entry_name = tk.Entry(frame_register)
entry_name.pack()

tk.Label(frame_register, text="Registration Number").pack()
entry_reg = tk.Entry(frame_register)
entry_reg.pack()

tk.Label(frame_register, text="Course / Role").pack()
entry_role = tk.Entry(frame_register)
entry_role.pack()

def save_member():
    name = entry_name.get()
    reg = entry_reg.get()
    role = entry_role.get()

    if not name or not reg or not role:
        messagebox.showerror("Error", "All fields are required")
        return

    db = connect_db()
    if db:
        cursor = db.cursor()
        cursor.execute(
            "INSERT INTO group_members (name, reg_no, role) VALUES (%s, %s, %s)",
            (name, reg, role)
        )
        db.commit()
        db.close()

        messagebox.showinfo("Success", "Member registered successfully")
        entry_name.delete(0, tk.END)
        entry_reg.delete(0, tk.END)
        entry_role.delete(0, tk.END)

tk.Button(frame_register, text="Register Member", command=save_member).pack(pady=5)
tk.Button(frame_register, text="Go to Main Page", command=lambda: frame_crud.tkraise()).pack()

# ---------------- PAGE 2: MAIN CRUD PAGE ----------------
tk.Label(frame_crud, text="Main Data Management", font=("Arial", 14)).pack(pady=10)

tk.Label(frame_crud, text="Student Name").pack()
entry_sname = tk.Entry(frame_crud)
entry_sname.pack()

tk.Label(frame_crud, text="Admission Number").pack()
entry_adm = tk.Entry(frame_crud)
entry_adm.pack()

tk.Label(frame_crud, text="Course").pack()
entry_course = tk.Entry(frame_crud)
entry_course.pack()

tk.Label(frame_crud, text="Email").pack()
entry_email = tk.Entry(frame_crud)
entry_email.pack()

# ---------------- CRUD FUNCTIONS ----------------
def add_record():
    sname = entry_sname.get()
    adm = entry_adm.get()
    course = entry_course.get()
    email = entry_email.get()

    if not sname or not adm or not course or not email:
        messagebox.showerror("Error", "All fields are required")
        return

    db = connect_db()
    if db:
        cursor = db.cursor()
        cursor.execute(
            "INSERT INTO main_records (student_name, admission_no, course, email) VALUES (%s, %s, %s, %s)",
            (sname, adm, course, email)
        )
        db.commit()
        db.close()
        messagebox.showinfo("Success", "Record added")

def view_records():
    db = connect_db()
    if db:
        cursor = db.cursor()
        cursor.execute("SELECT * FROM main_records")
        records = cursor.fetchall()
        db.close()

        if not records:
            messagebox.showinfo("Records", "No records found")
            return

        output = ""
        for r in records:
            output += f"{r}\n"

        messagebox.showinfo("Records", output)

def update_record():
    adm = entry_adm.get()
    course = entry_course.get()

    if not adm or not course:
        messagebox.showerror("Error", "Admission number and course required")
        return

    db = connect_db()
    if db:
        cursor = db.cursor()
        cursor.execute(
            "UPDATE main_records SET course=%s WHERE admission_no=%s",
            (course, adm)
        )
        db.commit()
        db.close()
        messagebox.showinfo("Success", "Record updated")

def delete_record():
    adm = entry_adm.get()

    if not adm:
        messagebox.showerror("Error", "Admission number required")
        return

    db = connect_db()
    if db:
        cursor = db.cursor()
        cursor.execute(
            "DELETE FROM main_records WHERE admission_no=%s",
            (adm,)
        )
        db.commit()
        db.close()
        messagebox.showinfo("Success", "Record deleted")

# ---------------- CRUD BUTTONS ----------------
tk.Button(frame_crud, text="Add Record", command=add_record).pack(pady=2)
tk.Button(frame_crud, text="View Records", command=view_records).pack(pady=2)
tk.Button(frame_crud, text="Update Record", command=update_record).pack(pady=2)
tk.Button(frame_crud, text="Delete Record", command=delete_record).pack(pady=2)
tk.Button(frame_crud, text="Back to Registration", command=lambda: frame_register.tkraise()).pack(pady=5)

# ---------------- START APP ----------------
frame_register.tkraise()
root.mainloop()
