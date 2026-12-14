
students = []

def add_student():
    name = input("Enter student name: ")
    marks = float(input("Enter student marks: "))

    student = {
        "name": name,
        "marks": marks
    }

    students.append(student)
    print("Student added successfully!")

def view_students():
    if not students:
        print("No student records found.")
    else:
        for student in students:
            print(f"Name: {student['name']}, Marks: {student['marks']}")

def calculate_grade():
    for student in students:
        marks = student["marks"]

        if marks >= 90:
            grade = "A"
        elif marks >= 75:
            grade = "B"
        elif marks >= 50:
            grade = "C"
        else:
            grade = "Fail"

        print(f"{student['name']} - Grade: {grade}")

while True:
    print("\n--- Student Management System ---")
    print("1. Add Student")
    print("2. View Students")
    print("3. Calculate Grades")
    print("4. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        add_student()
    elif choice == "2":
        view_students()
    elif choice == "3":
        calculate_grade()
    elif choice == "4":
        print("Application closed.")
        break
    else:
        print("Invalid choice. Try again.")
