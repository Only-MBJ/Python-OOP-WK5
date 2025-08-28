# ==========================
# Assignment: Classes & OOP
# ==========================

# --- Part 1: Smartphone Class with Inheritance ---

class Smartphone:
    # Constructor to initialize values
    def __init__(self, brand, model, storage):
        self.brand = brand
        self.model = model
        self.storage = storage

    # Method to show phone details
    def show_info(self):
        print(f"{self.brand} {self.model} with {self.storage}GB storage.")

    # Method to simulate making a call
    def make_call(self, number):
        print(f"Calling {number} from {self.model}...")


# Inheritance Example: Smartwatch extends Smartphone
class Smartwatch(Smartphone):
    def __init__(self, brand, model, storage, strap_color):
        # Call parent constructor
        super().__init__(brand, model, storage)
        self.strap_color = strap_color

    # Method overriding (Polymorphism)
    def show_info(self):
        print(f"{self.brand} {self.model} smartwatch with {self.strap_color} strap.")


# --- Part 2: Polymorphism Challenge with Vehicles ---

class Vehicle:
    def move(self):
        print("This vehicle moves...")

class Car(Vehicle):
    def move(self):
        print("The car is driving 🚗")

class Plane(Vehicle):
    def move(self):
        print("The plane is flying ✈️")

class Boat(Vehicle):
    def move(self):
        print("The boat is sailing 🚤")


# ==========================
# Run Program
# ==========================
if __name__ == "__main__":
    # Smartphone examples
    phone1 = Smartphone("Apple", "iPhone 14", 128)
    phone1.show_info()
    phone1.make_call("08101040154")

    watch1 = Smartwatch("Samsung", "Galaxy Watch", 16, "Black")
    watch1.show_info()

    print("\n--- Polymorphism Example with Vehicles ---")
    vehicles = [Car(), Plane(), Boat()]

    for v in vehicles:
        v.move()   # Each class behaves differently
