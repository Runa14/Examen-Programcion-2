
class User:
    def __init__(self, first_name, last_name, email, password):
        self.first_name = first_name
        self.last_name = last_name
        self.email = email
        self.password = password

class Product:
    def __init__(self, id, name, price):
        self.id = id
        self.name = name
        self.price = price

    def __str__(self):
        return f"ID: {self.id} | {self.name} - ${self.price}"

class UserManager:
    def __init__(self):
        self.users = []

    def register(self, fn, ln, email, pwd):
        for u in self.users:
            if u.email == email:
                print("Email already exists!")
                return False
        new_user = User(fn, ln, email, pwd)
        self.users.append(new_user)
        print("Registration complete.")
        return True

    def login(self, email, pwd):
        for u in self.users:
            if u.email == email and u.password == pwd:
                return u
        return None

class Cart:
    def __init__(self):
        self.items = []

    def add_to_cart(self, product):
        self.items.append(product)
        print(f"{product.name} added!")

    def show_cart(self):
        if not self.items:
            print("The cart is empty.")
            return
        total = 0
        print("\n--- Current Cart ---")
        for p in self.items:
            print(f"- {p.name}: ${p.price}")
            total += p.price
        print(f"Total to pay: ${total}")