import sqlite3
from pathlib import Path
from models import Student


class StudentDatabase:
    def __init__(self, db_path: Path) -> None:
        self.db_path = db_path
        self._init_db()

    def _connect(self) -> sqlite3.Connection:
        conn = sqlite3.connect(self.db_path)
        conn.row_factory = sqlite3.Row
        return conn

    def _init_db(self) -> None:
        with self._connect() as conn:
            conn.execute(
                """
                CREATE TABLE IF NOT EXISTS students (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    name TEXT NOT NULL,
                    email TEXT NOT NULL UNIQUE,
                    department TEXT NOT NULL,
                    gpa REAL NOT NULL
                )
                """
            )

    def add_student(self, student: Student) -> int:
        student.validate()
        with self._connect() as conn:
            cursor = conn.execute(
                """
                INSERT INTO students (name, email, department, gpa)
                VALUES (?, ?, ?, ?)
                """,
                (student.name.strip(), student.email.strip().lower(), student.department.strip(), student.gpa),
            )
            return int(cursor.lastrowid)

    def list_students(self) -> list[Student]:
        with self._connect() as conn:
            rows = conn.execute(
                "SELECT id, name, email, department, gpa FROM students ORDER BY id ASC"
            ).fetchall()
        return [
            Student(
                student_id=row["id"],
                name=row["name"],
                email=row["email"],
                department=row["department"],
                gpa=row["gpa"],
            )
            for row in rows
        ]

    def update_gpa(self, student_id: int, new_gpa: float) -> bool:
        with self._connect() as conn:
            row = conn.execute(
                "SELECT id, name, email, department, gpa FROM students WHERE id = ?",
                (student_id,),
            ).fetchone()
            if row is None:
                return False
            updated = Student(
                student_id=row["id"],
                name=row["name"],
                email=row["email"],
                department=row["department"],
                gpa=new_gpa,
            )
            updated.validate()
            conn.execute(
                "UPDATE students SET gpa = ? WHERE id = ?",
                (updated.gpa, student_id),
            )
            return True

    def delete_student(self, student_id: int) -> bool:
        with self._connect() as conn:
            cursor = conn.execute("DELETE FROM students WHERE id = ?", (student_id,))
            return cursor.rowcount > 0
