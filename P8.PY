from abc import ABC, abstractmethod

# ---------------- Abstract User ----------------
class User(ABC):
    def __init__(self, username, email):
        self.username = username
        self.email = email

    @abstractmethod
    def role(self):
        pass

    @abstractmethod
    def get_details(self):
        pass

# ---------------- Admin ----------------
class Admin(User):
    def __init__(self, username, email):
        super().__init__(username, email)

    def role(self):
        return "Admin"

    def get_details(self):
        return f"Admin: {self.username}, Email: {self.email}"

    # Add exams/questions
    def add_exam(self, exam):
        print(f"Admin {self.username} added exam: {exam.name}")
        return exam

    def add_question(self, exam, question):
        exam.add_question(question)
        print(f"Question added to exam {exam.name}: {question.text}")

# ---------------- Student ----------------
class Student(User):
    def __init__(self, username, email):
        super().__init__(username, email)
        self.scores = {}  # exam_name -> score

    def role(self):
        return "Student"

    def get_details(self):
        return f"Student: {self.username}, Email: {self.email}"

    def take_exam(self, exam):
        score = exam.conduct()
        self.scores[exam.name] = score
        print(f"{self.username} scored {score}/{len(exam.questions)} in {exam.name}")

# ---------------- Question ----------------
class Question:
    def __init__(self, text, options, answer):
        self.text = text
        self.options = options
        self.__answer = answer  # private

    def check_answer(self, ans):
        return ans == self.__answer

# ---------------- Exam ----------------
class Exam:
    def __init__(self, name):
        self.name = name
        self.questions = []

    def add_question(self, question):
        self.questions.append(question)

    def conduct(self):
        print(f"\nStarting Exam: {self.name}")
        score = 0
        for q in self.questions:
            print(f"Q: {q.text}")
            for i, opt in enumerate(q.options, start=1):
                print(f"{i}. {opt}")
            # For demo, simulate student always selecting first option
            ans = q.options[0]
            if q.check_answer(ans):
                score += 1
        return score

# ---------------- Demo ----------------
if __name__ == "__main__":
    # Admin adds exam/questions
    admin = Admin("MrSmith", "smith@example.com")
    exam1 = admin.add_exam(Exam("Python Basics"))

    q1 = Question("What is 2+2?", ["4", "3", "5"], "4")
    q2 = Question("Python is a ___?", ["Programming Language", "Snake", "Car"], "Programming Language")
    
    admin.add_question(exam1, q1)
    admin.add_question(exam1, q2)

    # Student takes exam
    student = Student("Alice", "alice@example.com")
    student.take_exam(exam1)

    # Show student scores
    print("\nScores:", student.scores)
