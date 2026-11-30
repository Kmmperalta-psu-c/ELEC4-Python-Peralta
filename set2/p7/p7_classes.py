
# Name: Kristine Mae M. Peralta
# Section: IV-BSIT-C
# Activity: P7 - Student Management System with Classes
# Date: November 27, 2026


# Student class
class Student:
    def __init__(self, student_id, name, course, grade):
        self.student_id = student_id
        self.name = name
        self.course = course
        self.__grade = grade if 0 <= grade <= 100 else 0

    def get_grade(self):
        return self.__grade

    def set_grade(self, new_grade):
        if isinstance(new_grade, (int, float)) and 0 <= new_grade <= 100:
            self.__grade = new_grade
            print("Grade updated successfully!")
        else:
            print("Invalid grade. Please enter a grade from 0 to 100.")

    def update_info(self, new_name, new_course):
        self.name = new_name
        self.course = new_course
        print("Student information updated successfully!")

    def display_info(self):
        print("Student ID:", self.student_id)
        print("Name:", self.name)
        print("Course:", self.course)
        print("Grade:", self.get_grade())
        print("-" * 35)


# Subject class
class Subject:
    def __init__(self, subject_code, subject_name):
        self.subject_code = subject_code
        self.subject_name = subject_name

    def display_subject(self):
        print(self.subject_code, "-", self.subject_name)


# Section class
class Section:
    def __init__(self, section_name):
        self.section_name = section_name
        self.students = []
        self.subjects = []

    def add_student(self, student):
        self.students.append(student)
        print(student.name, "has been added to", self.section_name)

    def add_subject(self, subject):
        self.subjects.append(subject)
        print(subject.subject_name, "has been added to the section.")

    def display_students(self):
        print("\n      STUDENT RECORDS      ")
        print("Section:", self.section_name)

        for student in self.students:
            student.display_info()

    def display_subjects(self):
        print("\n      SUBJECTS      ")

        for subject in self.subjects:
            subject.display_subject()


# Main program
def main():
    # Create a section
    bsit_section = Section("IV-BSIT-C")

    # Create subject objects
    subject1 = Subject("IT101", "Introduction to Computing")
    subject2 = Subject("IT102", "Computer Programming")

    # Add subjects to the section
    bsit_section.add_subject(subject1)
    bsit_section.add_subject(subject2)

    # Create three student objects
    student1 = Student("2023001", "Kristine Peralta", "BSIT", 90)
    student2 = Student("2023002", "Maricris Panuyas", "BSIT", 89)
    student3 = Student("2023003", "Mica Soriano", "BSIT", 95)

    # Add students to the section
    bsit_section.add_student(student1)
    bsit_section.add_student(student2)
    bsit_section.add_student(student3)

    # Update the information of one student
    print("\n      UPDATING STUDENT      ")
    student2.update_info("Mae Peralta", "BSIT-C")
    student2.set_grade(96)

    # Demonstrate grade validation
    print("\n      TESTING INVALID GRADE      ")
    student2.set_grade(105)

    # Display all students
    bsit_section.display_students()

    # Display all subjects
    bsit_section.display_subjects()


if __name__ == "__main__":
    main()
