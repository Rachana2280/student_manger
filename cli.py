from database import StudentDatabase
from models import Student


def _prompt_float(label: str) -> float:
    while True:
        raw = input(label).strip()
        try:
            return float(raw)
        except ValueError:
            print("Please enter a valid number.")


def _prompt_int(label: str) -> int:
    while True:
        raw = input(label).strip()
        try:
            return int(raw)
        except ValueError:
            print("Please enter a valid whole number.")


def _print_students(students: list[Student]) -> None:
    if not students:
        print("\nNo student records found.")
        return
    print("\nID  | Name                 | Email                     | Dept | GPA")
    print("-" * 76)
    for s in students:
        print(
            f"{str(s.student_id):<3} | {s.name[:20]:<20} | {s.email[:25]:<25} | "
            f"{s.department[:4]:<4} | {s.gpa:.2f}"
        )


def run_cli(db: StudentDatabase) -> None:
    while True:
        print("\n=== Student Manager ===")
        print("1. Add student")
        print("2. View all students")
        print("3. Update student GPA")
        print("4. Delete student")
        print("5. Exit")

        choice = input("Choose an option (1-5): ").strip()

        if choice == "1":
            name = input("Full name: ")
            email = input("Email: ")
            dept = input("Department (e.g., ECE, CSE): ")
            gpa = _prompt_float("GPA: ")
            try:
                student_id = db.add_student(Student(name=name, email=email, department=dept, gpa=gpa))
                print(f"Added student with ID {student_id}.")
            except Exception as exc:
                print(f"Error: {exc}")

        elif choice == "2":
            _print_students(db.list_students())

        elif choice == "3":
            student_id = _prompt_int("Student ID to update: ")
            new_gpa = _prompt_float("New GPA: ")
            try:
                if db.update_gpa(student_id, new_gpa):
                    print("GPA updated.")
                else:
                    print("Student ID not found.")
            except Exception as exc:
                print(f"Error: {exc}")

        elif choice == "4":
            student_id = _prompt_int("Student ID to delete: ")
            if db.delete_student(student_id):
                print("Student deleted.")
            else:
                print("Student ID not found.")

        elif choice == "5":
            print("Goodbye!")
            break

        else:
            print("Invalid choice. Pick 1 through 5.")
