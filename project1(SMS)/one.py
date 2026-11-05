"""
Student Course Registration System
Language : Python 3
Concepts : OOP, Dictionaries, CRUD, File Handling

Run from the console:  python registration_system.py
Registrations are saved to registrations.txt (one line per registration:
student_id,name,course_code) and reloaded automatically on start-up.
"""

import os

DATA_FILE = "registrations.txt"
MAX_COURSES_PER_STUDENT = 3


# --------------------------------------------------------------------------
# Classes
# --------------------------------------------------------------------------
class Student:
    def __init__(self, student_id, name):
        self.student_id = student_id
        self.name = name
        self.courses = []  # list of course codes

    def is_registered(self, code):
        return code in self.courses

    def add_course(self, code):
        self.courses.append(code)

    def remove_course(self, code):
        self.courses.remove(code)

    def label(self):
        return f"{self.name} ({self.student_id})"


class Course:
    def __init__(self, code, title, capacity):
        self.code = code
        self.title = title
        self.capacity = capacity
        self.enrolled = []  # list of student IDs

    def seats_left(self):
        return self.capacity - len(self.enrolled)

    def is_full(self):
        return self.seats_left() <= 0

    def enroll(self, student_id):
        self.enrolled.append(student_id)

    def remove(self, student_id):
        self.enrolled.remove(student_id)


class RegistrationSystem:
    def __init__(self, filename=DATA_FILE):
        self.filename = filename
        # Courses are kept in a dictionary: code -> Course
        self.courses = {
            "CS101": Course("CS101", "Programming", 2),
            "MA101": Course("MA101", "Mathematics", 30),
            "PH101": Course("PH101", "Physics", 30),
        }
        # Students dictionary: id -> Student
        self.students = {}
        self.load()

    # ---------------- File handling ----------------
    def load(self):
        """Load saved registrations (if the file exists)."""
        if not os.path.exists(self.filename):
            open(self.filename, "w").close()  # create empty file
            return
        with open(self.filename, "r") as f:
            for line in f:
                line = line.strip()
                if not line:
                    continue
                parts = line.split(",")
                if len(parts) != 3:
                    continue
                sid, name, code = parts
                if code not in self.courses:
                    continue
                student = self.students.setdefault(sid, Student(sid, name))
                if not student.is_registered(code):
                    student.add_course(code)
                    self.courses[code].enroll(sid)

    def save(self):
        """Write all registrations to the file."""
        with open(self.filename, "w") as f:
            for sid, student in self.students.items():
                for code in student.courses:
                    f.write(f"{sid},{student.name},{code}\n")

    # ---------------- CRUD operations ----------------
    def register(self, sid, name, code):
        # 1. Unknown course
        if code not in self.courses:
            return f"Course {code} does not exist."
        course = self.courses[code]
        student = self.students.get(sid)

        # 2. Duplicate registration
        if student and student.is_registered(code):
            return f"Student {sid} is already registered in {code}."
        # 3. Course full
        if course.is_full():
            return f"Course {code} is full."
        # 4. More than 3 courses
        if student and len(student.courses) >= MAX_COURSES_PER_STUDENT:
            return (f"Student {sid} cannot register for more than "
                    f"{MAX_COURSES_PER_STUDENT} courses.")

        if not student:
            student = Student(sid, name)
            self.students[sid] = student
        student.add_course(code)
        course.enroll(sid)
        self.save()
        return (f"Registered: {student.name} ({sid}) in {code} - {course.title}.\n"
                f"Seats left: {course.seats_left()}")

    def view_student(self, sid):
        student = self.students.get(sid)
        if not student:
            return f"Student {sid} not found."
        if not student.courses:
            return f"{student.label()} has no registered courses."
        lines = [f"{student.label()} is registered in:"]
        for code in student.courses:
            lines.append(f"  {code} - {self.courses[code].title}")
        return "\n".join(lines)

    def drop(self, sid, code):
        if code not in self.courses:
            return f"Course {code} does not exist."
        student = self.students.get(sid)
        if not student or not student.is_registered(code):
            return f"Student {sid} is not registered in {code}."
        course = self.courses[code]
        student.remove_course(code)
        course.remove(sid)
        self.save()
        return f"{student.label()} dropped {code}. Seats left: {course.seats_left()}"

    def view_courses(self):
        lines = ["Course list:"]
        for c in self.courses.values():
            lines.append(f"  {c.code} - {c.title} | Capacity: {c.capacity} "
                         f"| Enrolled: {len(c.enrolled)} | Seats left: {c.seats_left()}")
        return "\n".join(lines)


# --------------------------------------------------------------------------
# Console menu
# --------------------------------------------------------------------------
MENU = """
===== Student Course Registration =====
1. Register
2. View student
3. Drop course
4. View course list
5. Exit"""


def normalize_choice(text):
    text = text.strip().lower()
    aliases = {
        "1": "register", "register": "register",
        "2": "view", "view student": "view", "view": "view",
        "3": "drop", "drop course": "drop", "drop": "drop",
        "4": "courses", "view course list": "courses", "courses": "courses",
        "5": "exit", "exit": "exit", "quit": "exit",
    }
    return aliases.get(text)


def main():
    system = RegistrationSystem()
    while True:
        print(MENU)
        choice = normalize_choice(input("Menu: "))

        if choice == "register":
            sid = input("Student ID: ").strip().upper()
            name = input("Name: ").strip()
            code = input("Course: ").strip().upper()
            print(system.register(sid, name, code))
        elif choice == "view":
            sid = input("Student ID: ").strip().upper()
            print(system.view_student(sid))
        elif choice == "drop":
            sid = input("Student ID: ").strip().upper()
            code = input("Course: ").strip().upper()
            print(system.drop(sid, code))
        elif choice == "courses":
            print(system.view_courses())
        elif choice == "exit":
            print("Goodbye!")
            break
        else:
            print("Invalid menu option. Please try again.")


if __name__ == "__main__":
    main()