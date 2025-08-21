# ---------------- MenuItem ----------------
class MenuItem:
    def __init__(self, name, price):
        self.name = name
        self.price = price

    def __str__(self):
        return f"{self.name} - ₹{self.price}"


# ---------------- Customer ----------------
class Customer:
    def __init__(self, name):
        self.name = name

    def __str__(self):
        return f"Customer: {self.name}"


# ---------------- Order ----------------
class Order:
    def __init__(self, customer):
        self.customer = customer
        self.items = []

    def add_item(self, menu_item):
        self.items.append(menu_item)

    def remove_item(self, menu_item):
        if menu_item in self.items:
            self.items.remove(menu_item)

    def get_total(self):
        return sum(item.price for item in self.items)

    def __len__(self):
        return len(self.items)

    def __str__(self):
        return f"Order for {self.customer.name}: {len(self.items)} items"


# ---------------- Bill ----------------
class Bill:
    tax_rate = 0.05   # 5% tax (class variable)

    def __init__(self, order):
        self.order = order

    @staticmethod
    def calculate_tax(amount):
        return amount * Bill.tax_rate

    def generate_bill(self):
        subtotal = self.order.get_total()
        tax = Bill.calculate_tax(subtotal)
        total = subtotal + tax

        print("\n===== BILL =====")
        print(self.order.customer)
        for item in self.order.items:
            print(f"- {item.name}: ₹{item.price}")
        print(f"Subtotal: ₹{subtotal}")
        print(f"Tax (5%): ₹{tax}")
        print(f"Total: ₹{total}")
        print("================")


# ---------------- Demo ----------------
if __name__ == "__main__":
    # Create Menu
    pizza = MenuItem("Pizza", 200)
    burger = MenuItem("Burger", 120)
    coffee = MenuItem("Coffee", 80)

    # Customer
    cust1 = Customer("Alice")

    # Place Order
    order1 = Order(cust1)
    order1.add_item(pizza)
    order1.add_item(coffee)
    order1.add_item(burger)

    # Generate Bill
    bill1 = Bill(order1)
    bill1.generate_bill()
