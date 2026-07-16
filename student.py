class Student:
    def __init__(self, student_id, name, age, gender, course, year):
        self.student_id = student_id
        self.name = name
        self.age = age
        self.gender = gender
        self.course = course
        self.year = year

    def display(self):
        print("-" * 50)
        print(f"Student ID : {self.student_id}")
        print(f"Name       : {self.name}")
        print(f"Age        : {self.age}")
        print(f"Gender     : {self.gender}")
        print(f"Course     : {self.course}")
        print(f"Year       : {self.year}")


class StudentManagementSystem:
    def __init__(self):
        self.students = {}

    def add_student(self):
        student_id = input("Enter Student ID: ")

        if student_id in self.students:
            print("Student ID already exists.")
            return

        name = input("Enter Name: ")
        age = input("Enter Age: ")
        gender = input("Enter Gender: ")
        course = input("Enter Course: ")
        year = input("Enter Year of Study: ")

        self.students[student_id] = Student(
            student_id,
            name,
            age,
            gender,
            course,
            year
        )

        print("Student added successfully.")

    def view_students(self):
        if not self.students:
            print("No student records found.")
            return

        print("\n========== STUDENT RECORDS ==========")

        for student in self.students.values():
            student.display()

    def search_student(self):
        student_id = input("Enter Student ID: ")

        if student_id in self.students:
            self.students[student_id].display()
        else:
            print("Student not found.")

    def update_student(self):
        student_id = input("Enter Student ID: ")

        if student_id not in self.students:
            print("Student not found.")
            return

        student = self.students[student_id]

        student.name = input("Enter New Name: ")
        student.age = input("Enter New Age: ")
        student.gender = input("Enter New Gender: ")
        student.course = input("Enter New Course: ")
        student.year = input("Enter New Year of Study: ")

        print("Student updated successfully.")

    def delete_student(self):
        student_id = input("Enter Student ID: ")

        if student_id in self.students:
            del self.students[student_id]
            print("Student deleted successfully.")
        else:
            print("Student not found.")

    def menu(self):
        while True:
            print("\n")
            print("=" * 55)
            print("      UNIVERSITY STUDENT MANAGEMENT SYSTEM")
            print("=" * 55)
            print("1. Add Student")
            print("2. View All Students")
            print("3. Search Student")
            print("4. Update Student")
            print("5. Delete Student")
            print("6. Exit")

            choice = input("Enter your choice: ")

            if choice == "1":
                self.add_student()

            elif choice == "2":
                self.view_students()

            elif choice == "3":
                self.search_student()

            elif choice == "4":
                self.update_student()

            elif choice == "5":
                self.delete_student()

            elif choice == "6":
                print("Thank you for using the University Student Management System.")
                break

            else:
                print("Invalid choice. Please try again.")


if __name__ == "__main__":
    sms = StudentManagementSystem()
    sms.menu()