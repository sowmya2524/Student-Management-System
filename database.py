import sqlite3

# Create Database and Table
conn = sqlite3.connect("student.db")
cursor = conn.cursor()

cursor.execute("""
CREATE TABLE IF NOT EXISTS students(
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT,
    age INTEGER,
    course TEXT
)
""")

conn.commit()
conn.close()


# Add Student
def add_student():

    conn = sqlite3.connect("student.db")
    cursor = conn.cursor()

    name = input("Enter Student Name: ")
    age = input("Enter Student Age: ")
    course = input("Enter Student Course: ")

    cursor.execute(
        "INSERT INTO students(name, age, course) VALUES (?, ?, ?)",
        (name, age, course)
    )

    conn.commit()
    conn.close()

    print("Student Added Successfully!")


# View Students
def view_students():

    conn = sqlite3.connect("student.db")
    cursor = conn.cursor()

    cursor.execute("SELECT * FROM students")

    students = cursor.fetchall()

    if len(students) == 0:
        print("No Students Found!")

    else:
        print("\n========== STUDENT LIST ==========")

        for student in students:
            print("----------------------------")
            print("ID     :", student[0])
            print("Name   :", student[1])
            print("Age    :", student[2])
            print("Course :", student[3])

    conn.close()


# Search Student
def search_student():

    conn = sqlite3.connect("student.db")
    cursor = conn.cursor()

    name = input("Enter Student Name to Search: ")

    cursor.execute(
        "SELECT * FROM students WHERE name = ?",
        (name,)
    )

    student = cursor.fetchone()

    if student:
        print("\nStudent Found")
        print("----------------------------")
        print("ID     :", student[0])
        print("Name   :", student[1])
        print("Age    :", student[2])
        print("Course :", student[3])
        print("----------------------------")
    else:
        print("Student Not Found!")

    conn.close()


# Update Student
def update_student():

    conn = sqlite3.connect("student.db")
    cursor = conn.cursor()

    old_name = input("Enter Student Name to Update: ")

    cursor.execute(
        "SELECT * FROM students WHERE name = ?",
        (old_name,)
    )

    student = cursor.fetchone()

    if student:

        new_name = input("Enter New Name: ")
        new_age = input("Enter New Age: ")
        new_course = input("Enter New Course: ")

        cursor.execute("""
        UPDATE students
        SET name = ?, age = ?, course = ?
        WHERE name = ?
        """, (new_name, new_age, new_course, old_name))

        conn.commit()

        print("Student Updated Successfully!")

    else:
        print("Student Not Found!")

    conn.close()


# Delete Student
def delete_student():

    conn = sqlite3.connect("student.db")
    cursor = conn.cursor()

    name = input("Enter Student Name to Delete: ")

    cursor.execute(
        "SELECT * FROM students WHERE name = ?",
        (name,)
    )

    student = cursor.fetchone()

    if student:

        cursor.execute(
            "DELETE FROM students WHERE name = ?",
            (name,)
        )

        conn.commit()

        print("Student Deleted Successfully!")

    else:
        print("Student Not Found!")

    conn.close()