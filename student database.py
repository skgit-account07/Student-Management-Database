# Student Management System through Tkinter in Python
print("Student Management System through TKinter in Python")
print(" ")

from tkinter import *
from tkinter import ttk
from tkinter import messagebox
import sqlite3


# ---------------------- Database Setup ----------------------
con = sqlite3.connect("student.db")
cursor = con.cursor()
cursor.execute("""
    CREATE TABLE IF NOT EXISTS form_info (
        Roll TEXT PRIMARY KEY,
        Name TEXT,
        Email TEXT,
        Gender TEXT,
        Contact TEXT,
        DOB TEXT,
        Address TEXT
    )
""")
con.commit()


# ---------------------- Main Window ----------------------
root = Tk()
root.title("Student Database")
root.geometry("1000x650")
root.minsize(900, 500)
root.maxsize(1100, 700)


# ---------------------- Variables ----------------------
roll_var = StringVar()
name_var = StringVar()
email_var = StringVar()
gender_var = StringVar()
contact_var = StringVar()
dob_var = StringVar()
search_by_var = StringVar()
search_txt_var = StringVar()


# ---------------------- Functions ----------------------
def clear_fields():
    """Clears all input fields"""
    roll_var.set("")
    name_var.set("")
    email_var.set("")
    gender_var.set("")
    contact_var.set("")
    dob_var.set("")
    txt_address.delete("1.0", END)


def add_student():
    """Add new student to DB"""
    if roll_var.get() == "" or name_var.get() == "":
        messagebox.showerror("Error", "Roll No and Name are required!")
        return

    try:
        cursor.execute("""
            INSERT INTO forminfo(Roll, Name, Email, Gender, Contact, DOB, Address)
            VALUES (?, ?, ?, ?, ?, ?, ?)
        """, (
            roll_var.get(),
            name_var.get(),
            email_var.get(),
            gender_var.get(),
            contact_var.get(),
            dob_var.get(),
            txt_address.get("1.0", END).strip()
        ))
        con.commit()
        fetch_all_data()
        clear_fields()
        messagebox.showinfo("Success", "Record added successfully!")
    except sqlite3.IntegrityError:
        messagebox.showerror("Error", "Roll No already exists!")


def fetch_all_data():
    """Fetch all student records and display in table"""
    cursor.execute("SELECT * FROM forminfo")
    rows = cursor.fetchall()
    student_table.delete(*student_table.get_children())
    for row in rows:
        student_table.insert("", END, values=row)


def get_cursor(event):
    """Get selected row data and display in fields"""
    cursor_row = student_table.focus()
    contents = student_table.item(cursor_row)
    row = contents["values"]
    if row:
        roll_var.set(row[0])
        name_var.set(row[1])
        email_var.set(row[2])
        gender_var.set(row[3])
        contact_var.set(row[4])
        dob_var.set(row[5])
        txt_address.delete("1.0", END)
        txt_address.insert(END, row[6])


def update_student():
    """Update student record"""
    cursor.execute("""
        UPDATE forminfo
        SET Name=?, Email=?, Gender=?, Contact=?, DOB=?, Address=?
        WHERE Roll=?
    """, (
        name_var.get(),
        email_var.get(),
        gender_var.get(),
        contact_var.get(),
        dob_var.get(),
        txt_address.get("1.0", END).strip(),
        roll_var.get()
    ))
    con.commit()
    fetch_all_data()
    clear_fields()
    messagebox.showinfo("Success", "Record updated successfully!")


def delete_student():
    """Delete student record"""
    cursor.execute("DELETE FROM forminfo WHERE Roll=?", (roll_var.get(),))
    con.commit()
    fetch_all_data()
    clear_fields()
    messagebox.showinfo("Success", "Record deleted successfully!")


def search_data():
    """Search student by Roll, Name, or Contact"""
    search_by = combo_search.get()
    search_txt = txt_search.get()

    if search_by == "" or search_txt == "":
        messagebox.showerror("Error", "Please select search criteria and enter value")
        return

    field_map = {"Roll No": "Roll", "Name": "Name", "Contact": "Contact"}
    cursor.execute(f"SELECT * FROM forminfo WHERE {field_map[search_by]} LIKE ?", ('%' + search_txt + '%',))
    rows = cursor.fetchall()

    student_table.delete(*student_table.get_children())
    for row in rows:
        student_table.insert("", END, values=row)


# ---------------------- Frames ----------------------
frame1 = Frame(root, bg="lightgray", height=60)
frame1.pack(fill='x')

frame2 = Frame(root, bg="skyblue", bd=2, relief=RIDGE)
frame2.place(x=20, y=70, width=400, height=500)

detail_frame = Frame(root, bd=2, relief=RIDGE, bg="lightgray")
detail_frame.place(x=440, y=70, width=540, height=500)

title_label = Label(frame1, text="Student Management System", font=("Georgia", 20, "bold"), bg="white", fg="black")
title_label.pack(side=TOP, pady=10)

# ---------------------- Left Panel ----------------------
m_title = Label(frame2, text="Student Details", font=("Arial", 15, "bold"), bg="skyblue")
m_title.grid(row=0, column=0, columnspan=2, pady=10)

# Roll
Label(frame2, text="Roll No.", font=("Arial", 12), bg="skyblue").grid(row=1, column=0, pady=5, padx=10, sticky="w")
txt_roll = Entry(frame2, font=("Arial", 12), textvariable=roll_var)
txt_roll.grid(row=1, column=1, pady=5, padx=10, sticky="w")

# Name
Label(frame2, text="Name", font=("Arial", 12), bg="skyblue").grid(row=2, column=0, pady=5, padx=10, sticky="w")
txt_name = Entry(frame2, font=("Arial", 12), textvariable=name_var)
txt_name.grid(row=2, column=1, pady=5, padx=10, sticky="w")

# Email
Label(frame2, text="Email", font=("Arial", 12), bg="skyblue").grid(row=3, column=0, pady=5, padx=10, sticky="w")
txt_email = Entry(frame2, font=("Arial", 12), textvariable=email_var)
txt_email.grid(row=3, column=1, pady=5, padx=10, sticky="w")

# Gender
Label(frame2, text="Gender", font=("Arial", 12), bg="skyblue").grid(row=4, column=0, pady=5, padx=10, sticky="w")
combo_gender = ttk.Combobox(frame2, font=("Arial", 12), state="readonly", textvariable=gender_var)
combo_gender["values"] = ("Male", "Female", "Other")
combo_gender.grid(row=4, column=1, pady=5, padx=10, sticky="w")

# Contact
Label(frame2, text="Contact", font=("Arial", 12), bg="skyblue").grid(row=5, column=0, pady=5, padx=10, sticky="w")
txt_contact = Entry(frame2, font=("Arial", 12), textvariable=contact_var)
txt_contact.grid(row=5, column=1, pady=5, padx=10, sticky="w")

# DOB
Label(frame2, text="D.O.B", font=("Arial", 12), bg="skyblue").grid(row=6, column=0, pady=5, padx=10, sticky="w")
txt_dob = Entry(frame2, font=("Arial", 12), textvariable=dob_var)
txt_dob.grid(row=6, column=1, pady=5, padx=10, sticky="w")

# Address
Label(frame2, text="Address", font=("Arial", 12), bg="skyblue").grid(row=7, column=0, pady=5, padx=10, sticky="nw")
txt_address = Text(frame2, width=20, height=3, font=("Arial", 12))
txt_address.grid(row=7, column=1, pady=5, padx=10, sticky="w")

# Buttons
btn_frame = Frame(frame2, bd=1, relief=RIDGE, bg="lightgray")
btn_frame.place(x=10, y=400, width=370)

Button(btn_frame, text="Add", width=10, command=add_student).grid(row=0, column=0, padx=5, pady=10)
Button(btn_frame, text="Update", width=10, command=update_student).grid(row=0, column=1, padx=5, pady=10)
Button(btn_frame, text="Delete", width=10, command=delete_student).grid(row=0, column=2, padx=5, pady=10)
Button(btn_frame, text="Clear", width=10, command=clear_fields).grid(row=0, column=3, padx=5, pady=10)


# ---------------------- Right Panel ----------------------
lbl_search = Label(detail_frame, text="Search By", font=("Arial", 12), bg="lightgray")
lbl_search.grid(row=0, column=0, pady=10, padx=10, sticky="w")

combo_search = ttk.Combobox(detail_frame, font=("Arial", 12), state="readonly", width=10)
combo_search["values"] = ("Roll No", "Name", "Contact")
combo_search.grid(row=0, column=1, pady=10, padx=10)

txt_search = Entry(detail_frame, font=("Arial", 12), width=20)
txt_search.grid(row=0, column=2, pady=10, padx=10)

Button(detail_frame, text="Search", width=10, command=search_data).grid(row=0, column=3, padx=10, pady=10)
Button(detail_frame, text="Show All", width=10, command=fetch_all_data).grid(row=0, column=4, padx=10, pady=10)

# Table Frame
table_frame = Frame(detail_frame, bd=1, relief=RIDGE)
table_frame.place(x=10, y=60, width=510, height=400)

scroll_x = Scrollbar(table_frame, orient=HORIZONTAL)
scroll_y = Scrollbar(table_frame, orient=VERTICAL)

student_table = ttk.Treeview(
    table_frame,
    columns=("roll", "name", "email", "gender", "contact", "dob", "address"),
    xscrollcommand=scroll_x.set,
    yscrollcommand=scroll_y.set
)
scroll_x.pack(side=BOTTOM, fill=X)
scroll_y.pack(side=RIGHT, fill=Y)
scroll_x.config(command=student_table.xview)
scroll_y.config(command=student_table.yview)

student_table.heading("roll", text="Roll No")
student_table.heading("name", text="Name")
student_table.heading("email", text="E-mail")
student_table.heading("gender", text="Gender")
student_table.heading("contact", text="Contact")
student_table.heading("dob", text="D.O.B")
student_table.heading("address", text="Address")
student_table["show"] = "headings"

student_table.column("roll", width=65)
student_table.column("name", width=90)
student_table.column("email", width=120)
student_table.column("gender", width=70)
student_table.column("contact", width=100)
student_table.column("dob", width=80)
student_table.column("address", width=150)

student_table.pack(fill=BOTH, expand=True)

# ✅ Bind after creation
student_table.bind("<ButtonRelease-1>", get_cursor)

# ✅ Load all records on start
fetch_all_data()

root.mainloop()
