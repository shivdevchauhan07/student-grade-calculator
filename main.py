# Student Grade Calculator
# Author: Shivdev Pratap Singh Chauhan
# Project: BCA Academic Project

def get_grade(marks):
    if marks >= 90:
        return "A+"
    elif marks >= 80:
        return "A"
    elif marks >= 70:
        return "B"
    elif marks >= 60:
        return "C"
    elif marks >= 40:
        return "D"
    else:
        return "F (Fail)"

name = input("Enter student name: ")
marks = float(input("Enter marks (out of 100): "))

grade = get_grade(marks)
print(f"\nStudent: {name}")
print(f"Marks: {marks}")
print(f"Grade: {grade}")

# Day 2: Multiple subjects + average + GPA

def get_grade(avg):
    if avg >= 90:
        return "A+", 10.0
    elif avg >= 80:
        return "A", 9.0
    elif avg >= 70:
        return "B", 8.0
    elif avg >= 60:
        return "C", 7.0
    elif avg >= 40:
        return "D", 6.0
    else:
        return "F (Fail)", 0.0

def get_subjects():
    subjects = {}
    n = int(input("How many subjects? "))
    for i in range(n):
        name = input(f"  Subject {i+1} name: ")
        marks = float(input(f"  Marks for {name} (out of 100): "))
        subjects[name] = marks
    return subjects

# --- Main Program ---
print("=" * 40)
print("   STUDENT GRADE CALCULATOR")
print("=" * 40)

student_name = input("\nEnter student name: ")
subjects = get_subjects()

# Calculate average
total = sum(subjects.values())
average = total / len(subjects)
grade, gpa = get_grade(average)

# Display result
print("\n" + "=" * 40)
print(f"  Report for: {student_name}")
print("=" * 40)
for subject, marks in subjects.items():
    print(f"  {subject:<20} {marks}/100")
print("-" * 40)
print(f"  Average Marks : {average:.2f}")
print(f"  Grade         : {grade}")
print(f"  GPA           : {gpa}")
print("=" * 40)

# Day 3: Multiple students + class report

def get_grade(avg):
    if avg >= 90:
        return "A+", 10.0
    elif avg >= 80:
        return "A", 9.0
    elif avg >= 70:
        return "B", 8.0
    elif avg >= 60:
        return "C", 7.0
    elif avg >= 40:
        return "D", 6.0
    else:
        return "F (Fail)", 0.0

def get_subjects(num_subjects, subject_names):
    marks = {}
    for subject in subject_names:
        m = float(input(f"  Marks for {subject} (out of 100): "))
        marks[subject] = m
    return marks

def add_student(subject_names):
    print("\n--- Enter Student Details ---")
    name = input("Student name: ")
    marks = get_subjects(len(subject_names), subject_names)
    average = sum(marks.values()) / len(marks)
    grade, gpa = get_grade(average)
    return {
        "name": name,
        "marks": marks,
        "average": average,
        "grade": grade,
        "gpa": gpa
    }

def print_student_report(student):
    print("\n" + "=" * 45)
    print(f"  Report for: {student['name']}")
    print("=" * 45)
    for subject, marks in student["marks"].items():
        print(f"  {subject:<22} {marks}/100")
    print("-" * 45)
    print(f"  Average : {student['average']:.2f}")
    print(f"  Grade   : {student['grade']}")
    print(f"  GPA     : {student['gpa']}")
    print("=" * 45)

def print_class_report(students):
    print("\n" + "*" * 45)
    print("         CLASS SUMMARY REPORT")
    print("*" * 45)
    print(f"  {'Name':<20} {'Avg':>6} {'Grade':>6} {'GPA':>6}")
    print("-" * 45)
    for s in students:
        print(f"  {s['name']:<20} {s['average']:>6.2f} {s['grade']:>6} {s['gpa']:>6}")
    print("*" * 45)

    # Class topper
    topper = max(students, key=lambda s: s["average"])
    class_avg = sum(s["average"] for s in students) / len(students)
    print(f"\n  🏆 Class Topper : {topper['name']} ({topper['average']:.2f})")
    print(f"  📊 Class Average: {class_avg:.2f}")
    print("*" * 45)

# --- Main Program ---
print("=" * 45)
print("      STUDENT GRADE CALCULATOR v3")
print("=" * 45)

# Set up subjects once for whole class
num = int(input("\nHow many subjects? "))
subject_names = []
for i in range(num):
    s = input(f"  Subject {i+1} name: ")
    subject_names.append(s)

students = []
while True:
    student = add_student(subject_names)
    students.append(student)
    print_student_report(student)

    more = input("\nAdd another student? (yes/no): ").strip().lower()
    if more != "yes":
        break

print_class_report(students)

# Day 4: Save student data to CSV file

import csv
import os

FILE_NAME = "students.csv"

def get_grade(avg):
    if avg >= 90:
        return "A+", 10.0
    elif avg >= 80:
        return "A", 9.0
    elif avg >= 70:
        return "B", 8.0
    elif avg >= 60:
        return "C", 7.0
    elif avg >= 40:
        return "D", 6.0
    else:
        return "F (Fail)", 0.0

def get_subjects(subject_names):
    marks = {}
    for subject in subject_names:
        m = float(input(f"  Marks for {subject} (out of 100): "))
        marks[subject] = m
    return marks

def add_student(subject_names):
    print("\n--- Enter Student Details ---")
    name = input("Student name: ")
    marks = get_subjects(subject_names)
    average = sum(marks.values()) / len(marks)
    grade, gpa = get_grade(average)
    return {
        "name": name,
        "marks": marks,
        "average": average,
        "grade": grade,
        "gpa": gpa
    }

def save_to_csv(students, subject_names):
    # Check if file already exists
    file_exists = os.path.exists(FILE_NAME)

    with open(FILE_NAME, mode="a", newline="") as file:
        fieldnames = ["Name"] + subject_names + ["Average", "Grade", "GPA"]
        writer = csv.DictWriter(file, fieldnames=fieldnames)

        # Write header only if file is new
        if not file_exists:
            writer.writeheader()

        for s in students:
            row = {"Name": s["name"]}
            row.update(s["marks"])
            row["Average"] = round(s["average"], 2)
            row["Grade"] = s["grade"]
            row["GPA"] = s["gpa"]
            writer.writerow(row)

    print(f"\n✅ Data saved to '{FILE_NAME}' successfully!")

def print_student_report(student):
    print("\n" + "=" * 45)
    print(f"  Report for: {student['name']}")
    print("=" * 45)
    for subject, marks in student["marks"].items():
        print(f"  {subject:<22} {marks}/100")
    print("-" * 45)
    print(f"  Average : {student['average']:.2f}")
    print(f"  Grade   : {student['grade']}")
    print(f"  GPA     : {student['gpa']}")
    print("=" * 45)

def print_class_report(students):
    print("\n" + "*" * 45)
    print("         CLASS SUMMARY REPORT")
    print("*" * 45)
    print(f"  {'Name':<20} {'Avg':>6} {'Grade':>6} {'GPA':>6}")
    print("-" * 45)
    for s in students:
        print(f"  {s['name']:<20} {s['average']:>6.2f} {s['grade']:>6} {s['gpa']:>6}")
    print("*" * 45)

    topper = max(students, key=lambda s: s["average"])
    class_avg = sum(s["average"] for s in students) / len(students)
    print(f"\n  🏆 Class Topper : {topper['name']} ({topper['average']:.2f})")
    print(f"  📊 Class Average: {class_avg:.2f}")
    print("*" * 45)

# --- Main Program ---
print("=" * 45)
print("      STUDENT GRADE CALCULATOR v4")
print("=" * 45)

num = int(input("\nHow many subjects? "))
subject_names = []
for i in range(num):
    s = input(f"  Subject {i+1} name: ")
    subject_names.append(s)

students = []
while True:
    student = add_student(subject_names)
    students.append(student)
    print_student_report(student)

    more = input("\nAdd another student? (yes/no): ").strip().lower()
    if more != "yes":
        break

print_class_report(students)
save_to_csv(students, subject_names)

# Day 5: Load and display saved student data

import csv
import os

FILE_NAME = "students.csv"

def get_grade(avg):
    if avg >= 90:
        return "A+", 10.0
    elif avg >= 80:
        return "A", 9.0
    elif avg >= 70:
        return "B", 8.0
    elif avg >= 60:
        return "C", 7.0
    elif avg >= 40:
        return "D", 6.0
    else:
        return "F (Fail)", 0.0

def get_subjects(subject_names):
    marks = {}
    for subject in subject_names:
        m = float(input(f"  Marks for {subject} (out of 100): "))
        marks[subject] = m
    return marks

def add_student(subject_names):
    print("\n--- Enter Student Details ---")
    name = input("Student name: ")
    marks = get_subjects(subject_names)
    average = sum(marks.values()) / len(marks)
    grade, gpa = get_grade(average)
    return {
        "name": name,
        "marks": marks,
        "average": average,
        "grade": grade,
        "gpa": gpa
    }

def save_to_csv(students, subject_names):
    file_exists = os.path.exists(FILE_NAME)
    with open(FILE_NAME, mode="a", newline="") as file:
        fieldnames = ["Name"] + subject_names + ["Average", "Grade", "GPA"]
        writer = csv.DictWriter(file, fieldnames=fieldnames)
        if not file_exists:
            writer.writeheader()
        for s in students:
            row = {"Name": s["name"]}
            row.update(s["marks"])
            row["Average"] = round(s["average"], 2)
            row["Grade"] = s["grade"]
            row["GPA"] = s["gpa"]
            writer.writerow(row)
    print(f"\n✅ Data saved to '{FILE_NAME}' successfully!")

def load_from_csv():
    if not os.path.exists(FILE_NAME):
        print("\n⚠️  No saved data found. Add students first!")
        return []

    students = []
    with open(FILE_NAME, mode="r") as file:
        reader = csv.DictReader(file)
        for row in reader:
            students.append(row)
    return students

def view_all_records():
    students = load_from_csv()
    if not students:
        return

    # Get subject names (all columns except Name, Average, Grade, GPA)
    fixed_cols = {"Name", "Average", "Grade", "GPA"}
    subject_names = [k for k in students[0].keys() if k not in fixed_cols]

    print("\n" + "=" * 55)
    print("          ALL SAVED STUDENT RECORDS")
    print("=" * 55)
    print(f"  {'Name':<18}", end="")
    for sub in subject_names:
        print(f"  {sub[:8]:<8}", end="")
    print(f"  {'Avg':>6}  {'Grade':>5}  {'GPA':>4}")
    print("-" * 55)

    for s in students:
        print(f"  {s['Name']:<18}", end="")
        for sub in subject_names:
            print(f"  {s[sub]:<8}", end="")
        print(f"  {float(s['Average']):>6.2f}  {s['Grade']:>5}  {s['GPA']:>4}")

    print("=" * 55)
    print(f"\n  Total Records: {len(students)}")

def search_student():
    students = load_from_csv()
    if not students:
        return

    name = input("\nEnter student name to search: ").strip().lower()
    results = [s for s in students if s["Name"].lower() == name]

    if not results:
        print(f"\n❌ No record found for '{name}'")
        return

    fixed_cols = {"Name", "Average", "Grade", "GPA"}
    subject_names = [k for k in results[0].keys() if k not in fixed_cols]

    for s in results:
        print("\n" + "=" * 45)
        print(f"  Student : {s['Name']}")
        print("=" * 45)
        for sub in subject_names:
            print(f"  {sub:<22} {s[sub]}/100")
        print("-" * 45)
        print(f"  Average : {float(s['Average']):.2f}")
        print(f"  Grade   : {s['Grade']}")
        print(f"  GPA     : {s['GPA']}")
        print("=" * 45)

def print_student_report(student):
    print("\n" + "=" * 45)
    print(f"  Report for: {student['name']}")
    print("=" * 45)
    for subject, marks in student["marks"].items():
        print(f"  {subject:<22} {marks}/100")
    print("-" * 45)
    print(f"  Average : {student['average']:.2f}")
    print(f"  Grade   : {student['grade']}")
    print(f"  GPA     : {student['gpa']}")
    print("=" * 45)

def print_class_report(students):
    print("\n" + "*" * 45)
    print("         CLASS SUMMARY REPORT")
    print("*" * 45)
    print(f"  {'Name':<20} {'Avg':>6} {'Grade':>6} {'GPA':>6}")
    print("-" * 45)
    for s in students:
        print(f"  {s['name']:<20} {s['average']:>6.2f} {s['grade']:>6} {s['gpa']:>6}")
    print("*" * 45)
    topper = max(students, key=lambda s: s["average"])
    class_avg = sum(s["average"] for s in students) / len(students)
    print(f"\n  🏆 Class Topper : {topper['name']} ({topper['average']:.2f})")
    print(f"  📊 Class Average: {class_avg:.2f}")
    print("*" * 45)

def add_new_students():
    num = int(input("\nHow many subjects? "))
    subject_names = []
    for i in range(num):
        s = input(f"  Subject {i+1} name: ")
        subject_names.append(s)

    students = []
    while True:
        student = add_student(subject_names)
        students.append(student)
        print_student_report(student)
        more = input("\nAdd another student? (yes/no): ").strip().lower()
        if more != "yes":
            break

    print_class_report(students)
    save_to_csv(students, subject_names)

# --- Main Menu ---
while True:
    print("\n" + "=" * 45)
    print("      STUDENT GRADE CALCULATOR v5")
    print("=" * 45)
    print("  1. Add New Students")
    print("  2. View All Saved Records")
    print("  3. Search a Student")
    print("  4. Exit")
    print("=" * 45)

    choice = input("  Enter choice (1-4): ").strip()

    if choice == "1":
        add_new_students()
    elif choice == "2":
        view_all_records()
    elif choice == "3":
        search_student()
    elif choice == "4":
        print("\n  👋 Goodbye!\n")
        break
    else:
        print("\n  ⚠️  Invalid choice. Try again.")
        
# Day 6: Delete record + topper from saved file

import csv
import os

FILE_NAME = "students.csv"

def get_grade(avg):
    if avg >= 90:
        return "A+", 10.0
    elif avg >= 80:
        return "A", 9.0
    elif avg >= 70:
        return "B", 8.0
    elif avg >= 60:
        return "C", 7.0
    elif avg >= 40:
        return "D", 6.0
    else:
        return "F (Fail)", 0.0

def get_subjects(subject_names):
    marks = {}
    for subject in subject_names:
        m = float(input(f"  Marks for {subject} (out of 100): "))
        marks[subject] = m
    return marks

def add_student(subject_names):
    print("\n--- Enter Student Details ---")
    name = input("Student name: ")
    marks = get_subjects(subject_names)
    average = sum(marks.values()) / len(marks)
    grade, gpa = get_grade(average)
    return {
        "name": name,
        "marks": marks,
        "average": average,
        "grade": grade,
        "gpa": gpa
    }

def save_to_csv(students, subject_names):
    file_exists = os.path.exists(FILE_NAME)
    with open(FILE_NAME, mode="a", newline="") as file:
        fieldnames = ["Name"] + subject_names + ["Average", "Grade", "GPA"]
        writer = csv.DictWriter(file, fieldnames=fieldnames)
        if not file_exists:
            writer.writeheader()
        for s in students:
            row = {"Name": s["name"]}
            row.update(s["marks"])
            row["Average"] = round(s["average"], 2)
            row["Grade"] = s["grade"]
            row["GPA"] = s["gpa"]
            writer.writerow(row)
    print(f"\n✅ Data saved to '{FILE_NAME}' successfully!")

def load_from_csv():
    if not os.path.exists(FILE_NAME):
        print("\n⚠️  No saved data found. Add students first!")
        return []
    students = []
    with open(FILE_NAME, mode="r") as file:
        reader = csv.DictReader(file)
        for row in reader:
            students.append(row)
    return students

def write_all_to_csv(students):
    if not students:
        os.remove(FILE_NAME)
        return
    fieldnames = list(students[0].keys())
    with open(FILE_NAME, mode="w", newline="") as file:
        writer = csv.DictWriter(file, fieldnames=fieldnames)
        writer.writeheader()
        writer.writerows(students)

def view_all_records():
    students = load_from_csv()
    if not students:
        return
    fixed_cols = {"Name", "Average", "Grade", "GPA"}
    subject_names = [k for k in students[0].keys() if k not in fixed_cols]

    print("\n" + "=" * 55)
    print("          ALL SAVED STUDENT RECORDS")
    print("=" * 55)
    print(f"  {'Name':<18}", end="")
    for sub in subject_names:
        print(f"  {sub[:8]:<8}", end="")
    print(f"  {'Avg':>6}  {'Grade':>5}  {'GPA':>4}")
    print("-" * 55)
    for s in students:
        print(f"  {s['Name']:<18}", end="")
        for sub in subject_names:
            print(f"  {s[sub]:<8}", end="")
        print(f"  {float(s['Average']):>6.2f}  {s['Grade']:>5}  {s['GPA']:>4}")
    print("=" * 55)
    print(f"\n  Total Records: {len(students)}")

def search_student():
    students = load_from_csv()
    if not students:
        return
    name = input("\nEnter student name to search: ").strip().lower()
    results = [s for s in students if s["Name"].lower() == name]
    if not results:
        print(f"\n❌ No record found for '{name}'")
        return
    fixed_cols = {"Name", "Average", "Grade", "GPA"}
    subject_names = [k for k in results[0].keys() if k not in fixed_cols]
    for s in results:
        print("\n" + "=" * 45)
        print(f"  Student : {s['Name']}")
        print("=" * 45)
        for sub in subject_names:
            print(f"  {sub:<22} {s[sub]}/100")
        print("-" * 45)
        print(f"  Average : {float(s['Average']):.2f}")
        print(f"  Grade   : {s['Grade']}")
        print(f"  GPA     : {s['GPA']}")
        print("=" * 45)

def delete_student():
    students = load_from_csv()
    if not students:
        return
    name = input("\nEnter student name to delete: ").strip().lower()
    matched = [s for s in students if s["Name"].lower() == name]

    if not matched:
        print(f"\n❌ No record found for '{name}'")
        return

    print(f"\n  Found: {matched[0]['Name']} | Avg: {matched[0]['Average']} | Grade: {matched[0]['Grade']}")
    confirm = input("  Are you sure you want to delete? (yes/no): ").strip().lower()

    if confirm == "yes":
        updated = [s for s in students if s["Name"].lower() != name]
        write_all_to_csv(updated)
        print(f"\n✅ Record for '{matched[0]['Name']}' deleted successfully!")
    else:
        print("\n  ↩️  Delete cancelled.")

def show_topper():
    students = load_from_csv()
    if not students:
        return

    topper = max(students, key=lambda s: float(s["Average"]))
    class_avg = sum(float(s["Average"]) for s in students) / len(students)

    # Grade distribution count
    grade_counts = {}
    for s in students:
        g = s["Grade"]
        grade_counts[g] = grade_counts.get(g, 0) + 1

    print("\n" + "🏆" * 22)
    print("        TOPPER & CLASS STATISTICS")
    print("🏆" * 22)
    print(f"\n  🥇 Class Topper  : {topper['Name']}")
    print(f"  📈 Topper Avg    : {float(topper['Average']):.2f}")
    print(f"  🎓 Topper Grade  : {topper['Grade']}")
    print(f"  📊 Class Average : {class_avg:.2f}")
    print(f"  👥 Total Students: {len(students)}")
    print("\n  --- Grade Distribution ---")
    for grade, count in sorted(grade_counts.items()):
        bar = "█" * count
        print(f"  {grade:<6} {bar} ({count})")
    print("\n" + "🏆" * 22)

def print_student_report(student):
    print("\n" + "=" * 45)
    print(f"  Report for: {student['name']}")
    print("=" * 45)
    for subject, marks in student["marks"].items():
        print(f"  {subject:<22} {marks}/100")
    print("-" * 45)
    print(f"  Average : {student['average']:.2f}")
    print(f"  Grade   : {student['grade']}")
    print(f"  GPA     : {student['gpa']}")
    print("=" * 45)

def print_class_report(students):
    print("\n" + "*" * 45)
    print("         CLASS SUMMARY REPORT")
    print("*" * 45)
    print(f"  {'Name':<20} {'Avg':>6} {'Grade':>6} {'GPA':>6}")
    print("-" * 45)
    for s in students:
        print(f"  {s['name']:<20} {s['average']:>6.2f} {s['grade']:>6} {s['gpa']:>6}")
    print("*" * 45)
    topper = max(students, key=lambda s: s["average"])
    class_avg = sum(s["average"] for s in students) / len(students)
    print(f"\n  🏆 Class Topper : {topper['name']} ({topper['average']:.2f})")
    print(f"  📊 Class Average: {class_avg:.2f}")
    print("*" * 45)

def add_new_students():
    num = int(input("\nHow many subjects? "))
    subject_names = []
    for i in range(num):
        s = input(f"  Subject {i+1} name: ")
        subject_names.append(s)
    students = []
    while True:
        student = add_student(subject_names)
        students.append(student)
        print_student_report(student)
        more = input("\nAdd another student? (yes/no): ").strip().lower()
        if more != "yes":
            break
    print_class_report(students)
    save_to_csv(students, subject_names)

# --- Main Menu ---
while True:
    print("\n" + "=" * 45)
    print("      STUDENT GRADE CALCULATOR v6")
    print("=" * 45)
    print("  1. Add New Students")
    print("  2. View All Saved Records")
    print("  3. Search a Student")
    print("  4. Delete a Student Record")
    print("  5. Show Topper & Statistics")
    print("  6. Exit")
    print("=" * 45)

    choice = input("  Enter choice (1-6): ").strip()

    if choice == "1":
        add_new_students()
    elif choice == "2":
        view_all_records()
    elif choice == "3":
        search_student()
    elif choice == "4":
        delete_student()
    elif choice == "5":
        show_topper()
    elif choice == "6":
        print("\n  👋 Goodbye!\n")
        break
    else:
        print("\n  ⚠️  Invalid choice. Try again."

