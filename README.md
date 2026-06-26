# 🎓 Student Management System — Console App
**Cognetix Technology Internship | Level 1 — Project 2**

---

## Project Goals
Build a console-based application to manage student records using CSV file storage, implementing full CRUD (Create, Read, Update, Delete) operations with proper input validation.

---

## Features
| Feature | Description |
|---|---|
| Add Student | Collects ID, Name, Course, Email with full validation |
| Search Student | Find any student instantly by their ID |
| Delete Student | Remove a record after confirmation prompt |
| View All Students | Displays all records in a clean formatted table |
| Auto CSV Creation | `students.csv` is auto-created if missing |
| Persistent Storage | All data saved to CSV — survives restarts |

---

## Validation Rules
- Student ID must be **numeric** and **unique**
- Name and Course cannot be **empty**
- Email must contain **`@`**

---

## Folder Structure
```
student_management/
├── student_manager.py   ← Main script
├── students.csv         ← Auto-created data file
└── README.md            ← This file
```

---

## How to Run

### 1. Verify Python is installed
```bash
python --version
```

### 2. Navigate to the project folder
```bash
cd student_management
```

### 3. Run the script
```bash
python student_manager.py
```

---

## Sample Input / Output

### Add Student
```
── ADD STUDENT ──────────────────
  Enter Student ID  : 101
  Enter Name        : John Doe
  Enter Course      : BCA
  Enter Email       : john@gmail.com
  [SUCCESS] Student 'John Doe' (ID: 101) added successfully.
```

### View All Students
```
── ALL STUDENTS ─────────────────

  ID       Name                 Course          Email
  -----------------------------------------------------------------
  101      John Doe             BCA             john@gmail.com
  102      Alice Smith          CS              alice@yahoo.com

  Total students: 2
```

### Search Student
```
── SEARCH STUDENT ───────────────
  Enter Student ID to search: 101

  ✔ Student Found:
    ID     : 101
    Name   : John Doe
    Course : BCA
    Email  : john@gmail.com
```

### Delete Student
```
── DELETE STUDENT ───────────────
  Enter Student ID to delete: 102
  Confirm delete 'Alice Smith' (ID: 102)? [y/n]: y
  [SUCCESS] Student ID '102' deleted.
```

### Duplicate ID Error
```
  [ERROR] Student ID '101' already exists.
```

### Invalid Email Error
```
  [ERROR] Invalid email. Must contain '@'.
```

---

## Technologies Used
- **Language**: Python 3.x
- **Modules**: `csv`, `os` (all built-in)
- **Storage**: `students.csv`

---

## GitHub Submission Checklist
- [x] `student_manager.py` — main script
- [x] `students.csv` — data storage file
- [x] `README.md` — documentation
- [ ] Screenshots of add, search, delete, view *(take after running locally)*
