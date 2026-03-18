# Simple Student Manager

students = []

def add_student(name):
    students.append(name)
    print(f"{name} added successfully!")

def remove_student(name):
    if name in students:
        students.remove(name)
        print(f"{name} removed successfully!")
    else:
        print("Student not found!")

def show_students():
    if len(students) == 0:
        print("No students found.")
    else:
        print("Student List:")
        for s in students:
            print("-", s)

# Menu
while True:
    print("\n1. Add Student")
    print("2. Remove Student")
    print("3. Show Students")
    print("4. Exit")

    choice = input("Enter choice: ")

    if choice == "1":
        name = input("Enter student name: ")
        add_student(name)

    elif choice == "2":
        name = input("Enter student name to remove: ")
        remove_student(name)

    elif choice == "3":
        show_students()

    elif choice == "4":
        print("Exiting...")
        break

    else:
        print("Invalid choice!")
