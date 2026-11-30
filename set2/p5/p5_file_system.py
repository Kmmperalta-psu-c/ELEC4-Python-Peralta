# Name: Kristine Mae M. Peralta
# Section: IV-BSIT C
# Activity: P5 - Student Information File System
# Date: November 26, 2026

# Import os module to check if the file exists
import os

# Name of the text file
FILE_NAME = "students.txt"


# Load existing student records from the file
def load_records():
    
    records = []

    try:
        with open(FILE_NAME, "r") as file:
            for line in file:
                data = line.strip().split(",")

                if len(data) == 4:
                    records.append(data)

    except FileNotFoundError:
        print("No existing records found. Starting with an empty list.")

    return records

# Save all student records to the text file
def save_records(records):
    with open(FILE_NAME, "w") as file:
        for student in records:
            file.write(",".join(student) + "\n")

    print("\nStudent records saved successfully!")


# Add a new student record
def add_student(records):
    print("\n    ADD STUDENT    ")

    student_id = input("Enter Student ID: ")
    full_name = input("Enter Full Name: ")
    course_section = input("Enter Course/Section: ")

    try:
        average = float(input("Enter General Average: "))

        if average < 0 or average > 100:
            print("Error: Average must be between 0 and 100.")
            return

    except ValueError:
        print("Error: Please enter a valid number.")
        return

    student = [
        student_id,
        full_name,
        course_section,
        str(average)
    ]

    records.append(student)
    save_records(records)

    print("Student added successfully!")

# Display all student records
def display_records(records):
    print("\n    STUDENT RECORDS    ")

    if not records:
        print("No student records available.")
        return

    for student in records:
        print("\nStudent ID:", student[0])
        print("Full Name:", student[1])
        print("Course/Section:", student[2])
        print("General Average:", student[3])
        print("                       ")

    print("Total Students:", len(records))

# Search for a student using Student ID
def search_student(records):
    print("\n    SEARCH STUDENT    ")

    student_id = input("Enter Student ID to search: ")

    for student in records:
        if student[0] == student_id:
            print("\nStudent Found!\n")
            print("Student ID:", student[0])
            print("Full Name:", student[1])
            print("Course/Section:", student[2])
            print("General Average:", student[3])
            return

    print("Error: Student not found.")

# Update an existing student record
def update_student(records):
    print("\n    UPDATE STUDENT    ")

    student_id = input("Enter Student ID to update: ")

    for student in records:
        if student[0] == student_id:
            print("\nStudent found! Enter new information.")

            student[1] = input("Enter New Full Name: ")
            student[2] = input("Enter New Course/Section: ")

            try:
                average = float(input("Enter New General Average: "))

                if average < 0 or average > 100:
                    print("Error: Average must be between 0 and 100.")
                    return

            except ValueError:
                print("Error: Please enter a valid number.")
                return

            student[3] = str(average)

            save_records(records)
            print("Student information updated successfully!")
            return

    print("Error: Student not found.")

# Main menu of the student information system
def main():
    records = load_records()

    while True:
        print("\n      STUDENT INFORMATION SYSTEM      ")
        print("[1] Add Student")
        print("[2] Display All Students")
        print("[3] Search Student by ID")
        print("[4] Update Student Information")
        print("[5] Exit")

        choice = input("\nEnter your choice: ")

        if choice == "1":
            add_student(records)

        elif choice == "2":
            display_records(records)

        elif choice == "3":
            search_student(records)

        elif choice == "4":
            update_student(records)

        elif choice == "5":
            print("Thank you for using the Student Information System!")
            break

        else:
            print("Invalid choice! Please select from 1 to 5.")


# Run the program
if __name__ == "__main__":
    main()
