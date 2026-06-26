"""
Student Management System - Console App
Cognetix Technology Internship | Level 1 — Project 2
Language : Python 3.x
Storage  : students.csv
"""

import csv
import os

# ─────────────────────────────────────────────
#  CONSTANTS
# ─────────────────────────────────────────────
CSV_FILE  = "students.csv"
FIELDNAMES = ["id", "name", "course", "email"]


# ─────────────────────────────────────────────
#  FILE HANDLING FUNCTIONS
# ─────────────────────────────────────────────
def initialize_csv() -> None:
    """Create students.csv with header if it does not exist."""
    if not os.path.exists(CSV_FILE):
        with open(CSV_FILE, "w", newline="") as f:
            writer = csv.DictWriter(f, fieldnames=FIELDNAMES)
            writer.writeheader()
        print(f"  [INFO] '{CSV_FILE}' created automatically.")


def load_students() -> list:
    """Read all student records from CSV and return as list of dicts."""
    students = []
    try:
        with open(CSV_FILE, "r", newline="") as f:
            reader = csv.DictReader(f)
            for row in reader:
                students.append(row)
    except FileNotFoundError:
        initialize_csv()
    return students


def save_students(students: list) -> None:
    """Write the full student list back to CSV."""
    with open(CSV_FILE, "w", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=FIELDNAMES)
        writer.writeheader()
        writer.writerows(students)


# ─────────────────────────────────────────────
#  INPUT VALIDATION HELPERS
# ─────────────────────────────────────────────
def is_valid_id(student_id: str) -> bool:
    """ID must be a non-empty numeric string."""
    return student_id.strip().isdigit()


def is_valid_email(email: str) -> bool:
    """Basic check: email must contain '@'."""
    return "@" in email.strip()


def is_duplicate_id(students: list, student_id: str) -> bool:
    """Return True if ID already exists in records."""
    return any(s["id"] == student_id.strip() for s in students)


# ─────────────────────────────────────────────
#  CRUD OPERATIONS
# ─────────────────────────────────────────────
def add_student(students: list) -> None:
    """Collect student details, validate, and append to CSV."""
    print("\n── ADD STUDENT ──────────────────")

    # --- Student ID ---
    student_id = input("  Enter Student ID  : ").strip()
    if not is_valid_id(student_id):
        print("  [ERROR] ID must be numeric.")
        return
    if is_duplicate_id(students, student_id):
        print(f"  [ERROR] Student ID '{student_id}' already exists.")
        return

    # --- Name ---
    name = input("  Enter Name        : ").strip()
    if not name:
        print("  [ERROR] Name cannot be empty.")
        return

    # --- Course ---
    course = input("  Enter Course      : ").strip()
    if not course:
        print("  [ERROR] Course cannot be empty.")
        return

    # --- Email ---
    email = input("  Enter Email       : ").strip()
    if not is_valid_email(email):
        print("  [ERROR] Invalid email. Must contain '@'.")
        return

    # --- Save ---
    student = {"id": student_id, "name": name, "course": course, "email": email}
    students.append(student)
    save_students(students)
    print(f"  [SUCCESS] Student '{name}' (ID: {student_id}) added successfully.")


def search_student(students: list) -> None:
    """Search for a student by ID and display their details."""
    print("\n── SEARCH STUDENT ───────────────")
    student_id = input("  Enter Student ID to search: ").strip()

    for s in students:
        if s["id"] == student_id:
            print(f"\n  ✔ Student Found:")
            print(f"    ID     : {s['id']}")
            print(f"    Name   : {s['name']}")
            print(f"    Course : {s['course']}")
            print(f"    Email  : {s['email']}")
            return

    print(f"  [NOT FOUND] No student with ID '{student_id}'.")


def delete_student(students: list) -> None:
    """Remove a student record by ID after confirmation."""
    print("\n── DELETE STUDENT ───────────────")
    student_id = input("  Enter Student ID to delete: ").strip()

    for s in students:
        if s["id"] == student_id:
            confirm = input(
                f"  Confirm delete '{s['name']}' (ID: {student_id})? [y/n]: "
            ).strip().lower()
            if confirm == "y":
                students.remove(s)
                save_students(students)
                print(f"  [SUCCESS] Student ID '{student_id}' deleted.")
            else:
                print("  [CANCELLED] Deletion cancelled.")
            return

    print(f"  [NOT FOUND] No student with ID '{student_id}'.")


def view_all_students(students: list) -> None:
    """Display all student records in a formatted table."""
    print("\n── ALL STUDENTS ─────────────────")
    if not students:
        print("  No student records found.")
        return

    # Header
    print(f"\n  {'ID':<8} {'Name':<20} {'Course':<15} {'Email'}")
    print("  " + "-" * 65)
    for s in students:
        print(f"  {s['id']:<8} {s['name']:<20} {s['course']:<15} {s['email']}")
    print(f"\n  Total students: {len(students)}")


# ─────────────────────────────────────────────
#  MENU
# ─────────────────────────────────────────────
def display_menu() -> None:
    print("\n" + "=" * 42)
    print("    COGNETIX STUDENT MANAGEMENT")
    print("=" * 42)
    print("  1. Add Student")
    print("  2. Search Student")
    print("  3. Delete Student")
    print("  4. View All Students")
    print("  5. Exit")
    print("=" * 42)


def main() -> None:
    print("\nWelcome to Cognetix Student Management System!")
    initialize_csv()
    students = load_students()
    print(f"  Records loaded: {len(students)} student(s) found.")

    while True:
        display_menu()
        choice = input("  Enter your choice (1-5): ").strip()

        if choice == "1":
            add_student(students)
        elif choice == "2":
            search_student(students)
        elif choice == "3":
            delete_student(students)
        elif choice == "4":
            view_all_students(students)
        elif choice == "5":
            print("\nGoodbye! Exiting Cognetix Student Management System.\n")
            break
        else:
            print("  [ERROR] Invalid choice. Enter a number between 1 and 5.")


# ─────────────────────────────────────────────
#  ENTRY POINT
# ─────────────────────────────────────────────
if __name__ == "__main__":
    main()
