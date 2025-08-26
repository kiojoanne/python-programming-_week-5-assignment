# Activity 2: Polymorphism Challenge

class Vehicle:
    def move(self):
        print("Vehicle is moving...")

class Car(Vehicle):
    def move(self):
        print("Car is driving 🚗")

class Plane(Vehicle):
    def move(self):
        print("Plane is flying ✈")

class Boat(Vehicle):
    def move(self):
        print("Boat is sailing 🚤")

# --- Testing Polymorphism ---
vehicles = [Car(), Plane(), Boat()]

for v in vehicles:
    v.move()   # same method, but different outputs