from abc import ABC, abstractmethod
import datetime

# ---------------- Abstract Base Class ----------------
class Person(ABC):
    def __init__(self, name, age, gender):
        self.name = name
        self.age = age
        self.gender = gender

    @abstractmethod
    def role(self):
        pass

    @abstractmethod
    def get_details(self):
        pass


# ---------------- Doctor Class ----------------
class Doctor(Person):
    def __init__(self, name, age, gender, specialization):
        super().__init__(name, age, gender)
        self.specialization = specialization

    def role(self):
        return "Doctor"

    def get_details(self):
        return f"Dr. {self.name}, {self.age}, {self.gender}, Specialist in {self.specialization}"


# ---------------- Patient Class ----------------
class Patient(Person):
    def __init__(self, name, age, gender, patient_id):
        super().__init__(name, age, gender)
        self.patient_id = patient_id

    def role(self):
        return "Patient"

    def get_details(self):
        return f"Patient {self.name}, {self.age}, {self.gender}, ID: {self.patient_id}"


# ---------------- Appointment (Aggregation) ----------------
class Appointment:
    def __init__(self, doctor: Doctor, patient: Patient, date_time):
        self.doctor = doctor
        self.patient = patient
        self.date_time = date_time

    def __str__(self):
        return f"Appointment on {self.date_time} with {self.doctor.name} for {self.patient.name}"


# ---------------- Prescription (Aggregation) ----------------
class Prescription:
    def __init__(self, doctor: Doctor, patient: Patient, medicines):
        self.doctor = doctor
        self.patient = patient
        self.medicines = medicines
        self.date = datetime.date.today()

    def __str__(self):
        meds = ", ".join(self.medicines)
        return f"Prescription ({self.date})\nDoctor: {self.doctor.name}\nPatient: {self.patient.name}\nMedicines: {meds}"


# ---------------- Demo ----------------
if __name__ == "__main__":
    # Create Doctor and Patient
    doc1 = Doctor("Alice Smith", 40, "F", "Cardiology")
    pat1 = Patient("John Doe", 30, "M", "P123")

    print(doc1.get_details())
    print(pat1.get_details())

    # Book Appointment
    appt1 = Appointment(doc1, pat1, datetime.datetime(2025, 8, 25, 10, 30))
    print("\nBooking Appointment...")
    print(appt1)

    # Generate Prescription
    pres1 = Prescription(doc1, pat1, ["Aspirin", "Vitamin D", "Antibiotic"])
    print("\nGenerated Prescription:")
    print(pres1)
