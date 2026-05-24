students = {}

def add_student():
    name = input("Enter name: ")
    marks = input("Enter marks: ")
    students[name] = marks
    print("Student added successfully")

def show_students():
    print(students)

while True:
    print("\n1.Add Student")
    print("2.Show Students")
    print("3.Exit")

    choice = input("Enter choice: ")

    if choice == "1":
        add_student()

    elif choice == "2":
        show_students()

    elif choice == "3":
        break

    else:
        print("Invalid choice")