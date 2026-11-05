# Student Course Registration System
_<IDENTIFICATION OF STUDENT >_
NAME: `ADITYA KUMAR`
MENTOR:Have made this project in the presence of <Satyaprakash` Sir.(Mr. Satyaprakesh Sethy)

## 1. Project Overview
The Student Course Registration System is a console-based Python 3 program that lets students register for courses, drop courses, and view their registered courses. It enforces registration rules (seat capacity, duplicate registrations, unknown courses and a maximum of 3 courses per student) and saves every registration to a text file so data is not lost between runs.

The project is built using **Object-Oriented Programming**, **Dictionaries**, **CRUD operations** and **File Handling**.

## 2. Objectives
- Design a registration program using the classes `Student` and `Course`.
- Allow users to register for, drop and view courses.
- Reject invalid requests: full courses, duplicate registrations, unknown courses and more than 3 courses per student.
- Store course data in a dictionary with capacity and enrolled students.
- Save registrations to a file (`registrations.txt`) and reload them on start-up.
- Pass all four given test cases.

## 3. Features
- **Register** a student in a course (with validation).
- **View student** to see all courses a student is registered in.
- **Drop course** to remove a student from a course and free the seat.
- **View course list** showing capacity, enrolled count and seats left.
- **Input validation** with clear error messages.
- **Persistent storage** in `registrations.txt` (saved after every change, loaded at start).
- Menu options can be typed as a **name or a number** (e.g. `Register` or `1`).
- Student IDs and course codes are case-insensitive (`cs101` works as `CS101`).

## 4. Available Courses
| Code  | Title       | Capacity |
|-------|-------------|----------|
| CS101 | Programming | 2        |
| MA101 | Mathematics | 30       |
| PH101 | Physics     | 30       |

## 5. Requirements
- Python 3.6 or higher
- No external libraries (uses only the built-in `os` module)
- Any console/terminal (Command Prompt, PowerShell, Terminal, VS Code terminal)

## 6. Project Structure
```
.
├── one.py               # Complete project code (single Python file)
├── registrations.txt    # Data file (created automatically; starts empty)
├── README.md            # Project documentation
└── Screenshots.pdf      # Screenshots of all test cases
```

## 7. Program Design
- **`Student`**: stores `student_id`, name and the list of registered course codes. Methods: `is_registered()`, `add_course()`, `remove_course()`, `label()`.
- **`Course`**: stores `code`, `title`, `capacity` and the list of enrolled student IDs. Methods: `seats_left()`, `is_full()`, `enroll()`, `remove()`.
- **`RegistrationSystem`**: holds the courses dictionary (`{code: Course}`) and the students dictionary (`{id: Student}`). Methods: `register()`, `view_student()`, `drop()`, `view_courses()`, `load()`, `save()`.

### Validation order when registering
1. Course does not exist
2. Student is already registered in the course
3. Course is full
4. Student already has 3 courses

## 8. Execution Instructions
1. Make sure Python 3 is installed (`python --version`).
2. Place `one.py` in a folder. For the test cases, make sure `registrations.txt` is **empty or deleted** so the program starts clean.
3. Open a terminal in that folder and run:
   ```
   python one.py
   ```
   (On some systems use `python3 one.py`.)
4. Choose an option from the menu and enter the details when prompted.

### Menu
```
1. Register
2. View student
3. Drop course
4. View course list
5. Exit
```

## 9. Input / Output Details

### Inputs
| Operation   | Inputs requested                    |
|-------------|-------------------------------------|
| Register    | Student ID, Name, Course            |
| View student| Student ID                          |
| Drop course | Student ID, Course                  |
| View course list | none                           |

### Output messages
| Situation | Output |
|-----------|--------|
| Successful registration | `Registered: Riya (S101) in CS101 - Programming.` followed by `Seats left: 1` |
| Course full | `Course CS101 is full.` |
| Duplicate registration | `Student S101 is already registered in CS101.` |
| Unknown course | `Course EE999 does not exist.` |
| More than 3 courses | `Student S101 cannot register for more than 3 courses.` |
| Successful drop | `Riya (S101) dropped CS101. Seats left: 1` |
| Student has no courses | `Riya (S101) has no registered courses.` |
| Student not found | `Student S999 not found.` |
| Drop when not registered | `Student S101 is not registered in CS101.` |

### Data file format (`registrations.txt`)
Each line stores one registration as `StudentID,Name,CourseCode`:
```
S102,Arjun,CS101
```

## 10. Test Cases
Test cases are run in order, starting from an empty `registrations.txt`.

| Test Case | Input | Expected Output | Result |
|-----------|-------|-----------------|--------|
| **1. Normal Input** | Register, S101, Riya, CS101 | `Registered: Riya (S101) in CS101 - Programming.` / `Seats left: 1` | Pass |
| **2. Boundary / Minimum Input** | Register, S102, Arjun, CS101 | `Registered: Arjun (S102) in CS101 - Programming.` / `Seats left: 0` | Pass |
| **3a. Invalid Input** | Register, S103, Meera, CS101 | `Course CS101 is full.` | Pass |
| **3b. Invalid Input** | Register, S101, Riya, CS101 | `Student S101 is already registered in CS101.` | Pass |
| **3c. Invalid Input** | Register, S104, Neel, EE999 | `Course EE999 does not exist.` | Pass |
| **4a. Different Valid Scenario** | Drop course, S101, CS101 | `Riya (S101) dropped CS101. Seats left: 1` | Pass |
| **4b. Different Valid Scenario** | View student, S101 | `Riya (S101) has no registered courses.` | Pass |

## 11. Sample Run
```
Menu: Register
Student ID: S101
Name: Riya
Course: CS101
Registered: Riya (S101) in CS101 - Programming.
Seats left: 1
```

## 12. Concepts Used
- **OOP**: classes, objects, attributes and methods
- **Dictionaries**: storing courses and students by key
- **CRUD**: Create (register), Read (view), Update/Delete (drop)
- **File Handling**: reading from and writing to a text file
- **Conditional logic and loops**: menu-driven console interface

## 13. Limitations and Future Improvements
- Course list is fixed in the code; it could be loaded from a CSV file.
- Console-only interface; a GUI or web interface could be added.
- No login or authentication for students.

## 14. Author
- Name: _<Aditya Kumar>_
- Roll No. / Course: _<Btech_in computer science>_