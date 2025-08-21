from datetime import datetime

# ---------------- Base Class ----------------
class Vehicle:
    def __init__(self, vehicle_id, brand, base_rate):
        self.vehicle_id = vehicle_id
        self.brand = brand
        self.base_rate = base_rate
        self.__available = True   # private attribute

    def is_available(self):
        return self.__available

    def rent_out(self):
        if self.__available:
            self.__available = False
            return True
        return False

    def return_back(self):
        self.__available = True

    def calculate_rent(self, days):
        raise NotImplementedError("Subclasses must implement this method")


# ---------------- Derived Classes ----------------
class Car(Vehicle):
    def calculate_rent(self, days):
        return self.base_rate * days + 500  # Car has fixed maintenance fee


class Bike(Vehicle):
    def calculate_rent(self, days):
        return self.base_rate * days  # Simple rate, no extra charges


# ---------------- Customer ----------------
class Customer:
    customer_count = 0

    def __init__(self, name):
        self.name = name
        Customer.customer_count += 1

    @classmethod
    def get_customer_count(cls):
        return cls.customer_count


# ---------------- Rental ----------------
class Rental:
    def __init__(self, customer, vehicle, days):
        self.customer = customer
        self.vehicle = vehicle
        self.days = days
        self.start_date = datetime.now()
        self.end_date = None

    def rent_vehicle(self):
        if self.vehicle.rent_out():
            rent = self.vehicle.calculate_rent(self.days)
            total = rent + Rental.calculate_tax(rent)
            self.end_date = datetime.now()
            return f"{self.customer.name} rented {self.vehicle.brand} for {self.days} days. Total (incl. tax): {total}"
        else:
            return f"{self.vehicle.brand} is not available."

    def return_vehicle(self):
        self.vehicle.return_back()
        return f"{self.customer.name} returned {self.vehicle.brand}."

    @staticmethod
    def calculate_tax(amount):
        return amount * 0.05  # 5% tax
        

# ---------------- Demo ----------------
if __name__ == "__main__":
    # Vehicles
    car1 = Car("C101", "Toyota", 2000)
    bike1 = Bike("B201", "Yamaha", 500)

    # Customers
    cust1 = Customer("Alice")
    cust2 = Customer("Bob")

    print("Total Customers:", Customer.get_customer_count())

    # Rentals
    rental1 = Rental(cust1, car1, 3)
    print(rental1.rent_vehicle())   # Renting Car

    rental2 = Rental(cust2, bike1, 5)
    print(rental2.rent_vehicle())   # Renting Bike

    print(rental1.return_vehicle()) # Returning Car
