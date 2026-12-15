from dataclasses import dataclass
from config import MAX_GPA, MIN_GPA


@dataclass
class Student:
    name: str
    email: str
    department: str
    gpa: float
    student_id: int | None = None

    def validate(self) -> None:
        if not self.name.strip():
            raise ValueError("Student name cannot be empty.")
        if "@" not in self.email or "." not in self.email.split("@")[-1]:
            raise ValueError("Enter a valid email address.")
        if not self.department.strip():
            raise ValueError("Department cannot be empty.")
        if not (MIN_GPA <= self.gpa <= MAX_GPA):
            raise ValueError(f"GPA must be between {MIN_GPA} and {MAX_GPA}.")
