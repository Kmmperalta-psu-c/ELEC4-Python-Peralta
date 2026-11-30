# Name: Kristine Mae M. Peralta
# Section: IV-BSIT-C
# Activity: P8 - Inheritance and Polymorphism
# Date: November 30, 2026

# Parent class
class Person:
    def __init__(self, name, age):
        self.name = name
        self.age = age

    def introduce(self):
        print("Hello! My name is", self.name)
        print("I am", self.age, "years old.")

# Child class: Student
class Student(Person):
    def __init__(self, name, age, student_id, course):
        super().__init__(name, age)
        self.student_id = student_id
        self.course = course

    # Override the introduce method
    def introduce(self):
        print("\n      STUDENT INTRODUCTION      ")
        print("Hello! My name is", self.name)
        print("I am", self.age, "years old.")
        print("Student ID:", self.student_id)
        print("Course:", self.course)

# Child class: Teacher
class Teacher(Person):
    def __init__(self, name, age, subject, years_experience):
        super().__init__(name, age)
        self.subject = subject
        self.years_experience = years_experience

    # Override the introduce method
    def introduce(self):
        print("\n      TEACHER INTRODUCTION      ")
        print("Hello! My name is", self.name)
        print("I am", self.age, "years old.")
        print("Subject:", self.subject)
        print("Years of Experience:", self.years_experience)

# Main program
def main():
    # Create objects from different classes
    student1 = Student("Kristine Peralta", 21, "2026001", "BSIT")
    teacher1 = Teacher("Sir Carl Ferrer", 28, "Elec 3", 7)
    student2 = Student("Mae Mendez", 22, "2026002", "BSIT")

    # Store different objects in one list
    people = [student1, teacher1, student2]

    # Demonstrate polymorphism
    print("      INHERITANCE AND POLYMORPHISM      ")

    for person in people:
        person.introduce()

if __name__ == "__main__":
    main()
