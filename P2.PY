# ------------------ Base Class ------------------
class Person:
    def __init__(self, name, pid):
        self.name = name
        self.id = pid

    def __str__(self):
        return f"{self.name} (ID: {self.id})"

# ------------------ Student ------------------
class Student(Person):
    def __init__(self, name, sid):
        super().__init__(name, sid)
        self.__marks = {}   # private: subject -> marks

    def get_marks(self):
        return self.__marks.copy()  # secure access (no direct modify)

    def _update_mark(self, subject, mark):  # internal update (called by Teacher)
        self.__marks[subject] = mark

# ------------------ Teacher ------------------
class Teacher(Person):
    def update_marks(self, student, subject, marks):
        student._update_mark(subject, marks)  # Teacher allowed
        print(f"{self.name} updated {student.name}'s {subject.name} marks to {marks}")

# ------------------ Subject ------------------
class Subject:
    def __init__(self, name, max_marks=100):
        self.name = name
        self.max_marks = max_marks

    def __str__(self):
        return f"Subject: {self.name} (Max {self.max_marks})"

# ------------------ ReportCard ------------------
class ReportCard:
    def __init__(self, student, grading_system="percentage"):
        self.student = student
        self.grading_system = grading_system

    def generate(self):
        marks = self.student.get_marks()
        report = f"\nReport Card for {self.student.name}\n"
        report += "-" * 30 + "\n"

        for subject, mark in marks.items():
            grade = self.get_grade(mark, subject.max_marks)
            report += f"{subject.name}: {mark}/{subject.max_marks} -> {grade}\n"

        return report

    # Polymorphic grading
    def get_grade(self, mark, max_marks):
        if self.grading_system == "percentage":
            return f"{(mark/max_marks)*100:.2f}%"
        elif self.grading_system == "letter":
            pct = (mark/max_marks)*100
            if pct >= 90: return "A"
            elif pct >= 75: return "B"
            elif pct >= 60: return "C"
            elif pct >= 40: return "D"
            else: return "F"
        elif self.grading_system == "passfail":
            return "Pass" if mark >= max_marks*0.4 else "Fail"
        else:
            return "Unknown"
if __name__ == "__main__":
    # Subjects
    math = Subject("Mathematics")
    science = Subject("Science")
    english = Subject("English")

    # People
    student1 = Student("Alice", 101)
    teacher1 = Teacher("Mr. Smith", 201)

    # Teacher updates marks
    teacher1.update_marks(student1, math, 95)
    teacher1.update_marks(student1, science, 82)
    teacher1.update_marks(student1, english, 68)

    # Generate reports with different grading systems
    rc1 = ReportCard(student1, grading_system="percentage")
    print(rc1.generate())

    rc2 = ReportCard(student1, grading_system="letter")
    print(rc2.generate())

    rc3 = ReportCard(student1, grading_system="passfail")
    print(rc3.generate())
