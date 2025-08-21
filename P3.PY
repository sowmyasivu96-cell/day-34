# ------------------ Product ------------------
class Product:
    def __init__(self, name, price):
        self.name = name
        self.price = price

    def __str__(self):
        return f"{self.name} - ${self.price:.2f}"

# ------------------ Cart ------------------
class Cart:
    def __init__(self):
        self.items = []

    # Normal method
    def add_product(self, product):
        self.items.append(product)

    def remove_product(self, product):
        if product in self.items:
            self.items.remove(product)

    def total_cost(self):
        return sum(p.price for p in self.items)

    # Dunder methods
    def __add__(self, product):
        """Add product using cart + product"""
        self.add_product(product)
        return self

    def __getitem__(self, index):
        return self.items[index]

    def __contains__(self, product):
        return product in self.items

    def __len__(self):
        return len(self.items)

    def __str__(self):
        return "\n".join(str(p) for p in self.items) if self.items else "Cart is empty."

# ------------------ User ------------------
class User:
    def __init__(self, username):
        self.username = username
        self.cart = Cart()

    def __str__(self):
        return f"User: {self.username}"

# ------------------ Order (inherits Cart) ------------------
class Order(Cart):
    def __init__(self, user, discount=0.0):
        super().__init__()
        self.user = user
        self.discount = discount

    def final_amount(self):
        subtotal = self.total_cost()
        subtotal -= subtotal * self.discount
        tax = self.calculate_tax(subtotal)
        return subtotal + tax

    @staticmethod
    def calculate_tax(amount, rate=0.05):  # 5% tax
        return amount * rate
if __name__ == "__main__":
    # Products
    p1 = Product("Laptop", 1000)
    p2 = Product("Phone", 500)
    p3 = Product("Headphones", 100)

    # User
    u1 = User("Alice")

    # Add products using method and dunder
    u1.cart.add_product(p1)
    u1.cart = u1.cart + p2  # using __add__
    u1.cart = u1.cart + p3

    print("User's Cart:")
    print(u1.cart)
    print(f"Total Items: {len(u1.cart)}")

    # Access with __getitem__
    print("\nFirst product in cart:", u1.cart[0])

    # Check if product exists with __contains__
    print("Is Phone in cart?", p2 in u1.cart)

    # Place Order with 10% discount
    order1 = Order(u1, discount=0.1)
    order1.items = u1.cart.items.copy()  # transfer cart to order

    print("\nFinal Bill")
    print("Subtotal:", u1.cart.total_cost())
    print("Final Amount after discount + tax:", order1.final_amount())
