# ---------------- Person ----------------
class Person:
    def __init__(self, name, age, gender):
        self.name = name
        self.age = age
        self.gender = gender

    def get_details(self):
        return f"{self.name}, Age: {self.age}, Gender: {self.gender}"


# ---------------- Department ----------------
class Department:
    def __init__(self, name, seats):
        self.name = name
        self.seats = seats

    def __str__(self):
        return f"Department: {self.name}, Seats: {self.seats}"


# ---------------- AdmissionForm ----------------
class AdmissionForm:
    def __init__(self, student, documents_verified=False):
        self.student = student
        self.__documents_verified = documents_verified  # private

    def verify_documents(self):
        self.__documents_verified = True
        print(f"Documents verified for {self.student.name}")

    def is_verified(self):
        return self.__documents_verified


# ---------------- Student ----------------
class Student(Person):
    def __init__(self, name, age, gender, student_id, marks):
        super().__init__(name, age, gender)  # call parent constructor
        self.student_id = student_id
        self.__marks = marks   # private
        self.department = None

    def allocate_department(self, department):
        self.department = department
        print(f"{self.name} allocated to {department.name}")

    def get_marks(self):
        return self.__marks

    def __str__(self):
        dept_name = self.department.name if self.department else "Not allocated"
        return f"Student: {self.name}, ID: {self.student_id}, Dept: {dept_name}"


# ---------------- Demo ----------------
if __name__ == "__main__":
    # Create Department
    cs_dept = Department("Computer Science", 50)
    ee_dept = Department("Electrical Engineering", 40)

    # Create Student
    student1 = Student("Alice", 18, "F", "S1001", 95)
    student2 = Student("Bob", 19, "M", "S1002", 88)

    # Admission Forms
    form1 = AdmissionForm(student1)
    form2 = AdmissionForm(student2)

    # Verify Documents
    form1.verify_documents()
    form2.verify_documents()

    # Allocate Departments
    student1.allocate_department(cs_dept)
    student2.allocate_department(ee_dept)

    # Show Student Info
    print(student1)
    print(student2)
