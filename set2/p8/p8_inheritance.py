# Name: JENELLE M. SABAL
# Section: IV-BSIT C
# Activity: P8: Inheritance and Polymorphism
# Date: November 20, 2026



# PARENT CLASS
class Person:
    def __init__(self, name, age):
        self.name = name
        self.age = age

    def introduce(self):
        print(f"Hello! My name is {self.name}.")
        print(f"I am {self.age} years old.")


# CHILD CLASS 1: STUDENT
class Student(Person):
    def __init__(self, name, age, student_id, course):
        # Initialize the common attributes from Person
        super().__init__(name, age)

        # Student-specific attributes
        self.student_id = student_id
        self.course = course

    # Override the introduce() method
    def introduce(self):
        print("\n--- STUDENT INTRODUCTION ---")
        print(f"Name: {self.name}")
        print(f"Age: {self.age}")
        print(f"Student ID: {self.student_id}")
        print(f"Course: {self.course}")
        print("I am a student.")


# CHILD CLASS 2: TEACHER
class Teacher(Person):
    def __init__(self, name, age, employee_id, subject):
        # Initialize the common attributes from Person
        super().__init__(name, age)

        # Teacher-specific attributes
        self.employee_id = employee_id
        self.subject = subject

    # Override the introduce() method
    def introduce(self):
        print("\n--- TEACHER INTRODUCTION ---")
        print(f"Name: {self.name}")
        print(f"Age: {self.age}")
        print(f"Employee ID: {self.employee_id}")
        print(f"Subject: {self.subject}")
        print("I am a teacher.")


# MAIN PROGRAM
def main():
    print("===================================")
    print("   INHERITANCE AND POLYMORPHISM")
    print("===================================")

    # Create objects from different classes
    person1 = Person("Alex Reyes", 30)

    student1 = Student(
        "Maria Santos", 20, "2026-001", "BSIT"
    )

    student2 = Student(
        "Juan Cruz", 21, "2026-002", "BSIT"
    )

    teacher1 = Teacher(
        "Mr. Daniel Garcia", 35, "T-101", "Python Programming"
    )

    teacher2 = Teacher(
        "Ms. Angela Lopez", 32, "T-102", "Database Management"
    )

    # Put different objects in one list
    people = [person1, student1, student2, teacher1, teacher2]

    # POLYMORPHISM:
    # The same introduce() call produces different outputs
    # depending on the object's class.
    print("\n========== PEOPLE INFORMATION ==========")

    for person in people:
        person.introduce()

    print("\n===================================")
    print("       PROGRAM FINISHED")
    print("===================================")


if __name__ == "__main__":
    main()


# EXPLANATION:
# This program demonstrates inheritance because Student and Teacher
# inherit the common name and age attributes from the Person class.
# Both child classes use super().__init__() to initialize these attributes.
# They also override the introduce() method to display different information.
# Polymorphism is demonstrated by placing different objects in one list
# and calling introduce() on each object using the same loop.
