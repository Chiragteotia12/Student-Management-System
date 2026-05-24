import json
import os
from datetime import datetime

FILE_NAME = "students.json"


# ---------------- FILE HANDLING ---------------- #

def load_data():
    if os.path.exists(FILE_NAME):
        with open(FILE_NAME, "r") as file:
            return json.load(file)
    return {}


def save_data(data):
    with open(FILE_NAME, "w") as file:
        json.dump(data, file, indent=4)


students = load_data()


# ---------------- FUNCTIONS ---------------- #

def add_student():
    roll_no = input("Enter Roll Number: ")

    if roll_no in students:
        print("Student already exists!")
        return

    name = input("Enter Name: ")
    age = input("Enter Age: ")
    course = input("Enter Course: ")

    marks = {}
    subjects = int(input("How many subjects? "))

    for i in range(subjects):
        subject = input(f"Enter Subject {i+1} Name: ")
        score = float(input(f"Enter Marks in {subject}: "))
        marks[subject] = score

    average = sum(marks.values()) / len(marks)

    if average >= 90:
        grade = "A+"
    elif average >= 75:
        grade = "A"
    elif average >= 60:
        grade = "B"
    elif average >= 40:
        grade = "C"
    else:
        grade = "Fail"

    students[roll_no] = {
        "name": name,
        "age": age,
        "course": course,
        "marks": marks,
        "average": round(average, 2),
        "grade": grade,
        "created_at": str(datetime.now())
    }

    save_data(students)
    print("Student added successfully!")


def display_students():
    if not students:
        print("No student records found.")
        return

    print("\n========== STUDENT RECORDS ==========\n")

    for roll_no, details in students.items():
        print(f"Roll No   : {roll_no}")
        print(f"Name      : {details['name']}")
        print(f"Age       : {details['age']}")
        print(f"Course    : {details['course']}")

        print("Marks:")
        for subject, score in details["marks"].items():
            print(f"   {subject}: {score}")

        print(f"Average   : {details['average']}")
        print(f"Grade     : {details['grade']}")
        print(f"Created At: {details['created_at']}")
        print("-" * 40)


def search_student():
    roll_no = input("Enter Roll Number to Search: ")

    if roll_no in students:
        details = students[roll_no]

        print("\nStudent Found!")
        print(f"Name    : {details['name']}")
        print(f"Course  : {details['course']}")
        print(f"Average : {details['average']}")
        print(f"Grade   : {details['grade']}")
    else:
        print("Student not found!")


def update_student():
    roll_no = input("Enter Roll Number to Update: ")

    if roll_no not in students:
        print("Student not found!")
        return

    print("Leave blank to keep old value.")

    name = input("Enter New Name: ")
    age = input("Enter New Age: ")
    course = input("Enter New Course: ")

    if name:
        students[roll_no]["name"] = name

    if age:
        students[roll_no]["age"] = age

    if course:
        students[roll_no]["course"] = course

    save_data(students)
    print("Student updated successfully!")


def delete_student():
    roll_no = input("Enter Roll Number to Delete: ")

    if roll_no in students:
        del students[roll_no]
        save_data(students)
        print("Student deleted successfully!")
    else:
        print("Student not found!")


def topper_student():
    if not students:
        print("No records found.")
        return

    topper = max(students.items(), key=lambda x: x[1]["average"])

    print("\n========== TOPPER ==========")
    print(f"Roll No : {topper[0]}")
    print(f"Name    : {topper[1]['name']}")
    print(f"Average : {topper[1]['average']}")
    print(f"Grade   : {topper[1]['grade']}")


def total_students():
    print(f"\nTotal Students: {len(students)}")


# ---------------- MAIN MENU ---------------- #

while True:
    print("\n========== STUDENT MANAGEMENT SYSTEM ==========")
    print("1. Add Student")
    print("2. Display Students")
    print("3. Search Student")
    print("4. Update Student")
    print("5. Delete Student")
    print("6. Show Topper")
    print("7. Total Students")
    print("8. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        add_student()

    elif choice == "2":
        display_students()

    elif choice == "3":
        search_student()

    elif choice == "4":
        update_student()

    elif choice == "5":
        delete_student()

    elif choice == "6":
        topper_student()

    elif choice == "7":
        total_students()

    elif choice == "8":
        print("Thank You for Using the System!")
        break

    else:
        print("Invalid Choice! Please try again.")