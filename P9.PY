# ---------------- Member ----------------
class Member:
    total_members = 0  # class variable

    def __init__(self, name, age):
        self.name = name
        self.age = age
        self.sessions = []
        Member.total_members += 1

    def register_sessions(self, *sessions):
        """Register for multiple gym sessions"""
        for session in sessions:
            self.sessions.append(session)

    @classmethod
    def get_total_members(cls):
        return cls.total_members

    def __str__(self):
        return f"Member: {self.name}, Age: {self.age}, Sessions: {self.sessions}"

# ---------------- Trainer ----------------
class Trainer:
    def __init__(self, name, specialization):
        self.name = name
        self.specialization = specialization

    def __str__(self):
        return f"Trainer: {self.name}, Specialization: {self.specialization}"

# ---------------- Schedule ----------------
class Schedule:
    def __init__(self, day, time):
        self.day = day
        self.time = time

    def __str__(self):
        return f"{self.day} at {self.time}"

# ---------------- Subscription ----------------
class Subscription:
    def __init__(self, member, trainer, schedules):
        self.member = member
        self.trainer = trainer
        self.schedules = schedules  # list of Schedule objects

    def show_details(self):
        print(f"\nSubscription Details for {self.member.name}:")
        print(f"Trainer: {self.trainer.name}")
        print("Schedules:")
        for s in self.schedules:
            print(f"- {s}")
if __name__ == "__main__":
    # Trainers
    trainer1 = Trainer("John", "Weight Training")
    trainer2 = Trainer("Emma", "Yoga")

    # Members
    member1 = Member("Alice", 25)
    member2 = Member("Bob", 30)

    # Register sessions using *args
    member1.register_sessions("Cardio", "Strength Training")
    member2.register_sessions("Yoga", "Pilates", "Zumba")

    # Schedules
    schedule1 = Schedule("Monday", "6AM")
    schedule2 = Schedule("Wednesday", "7AM")
    schedule3 = Schedule("Friday", "5PM")

    # Subscriptions
    sub1 = Subscription(member1, trainer1, [schedule1, schedule2])
    sub2 = Subscription(member2, trainer2, [schedule2, schedule3])

    # Show Details
    sub1.show_details()
    sub2.show_details()

    # Total Members
    print("\nTotal Gym Members:", Member.get_total_members())
