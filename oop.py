# Base Superhero class
class Superhero:
    def __init__(self, name, alias, power_level):
        self.name = name
        self.alias = alias
        self.power_level = power_level

    def display_info(self):
        print(f"Name: {self.name} | Alias: {self.alias} | Power Level: {self.power_level}")

    def use_power(self):
        print(f"{self.alias} uses a generic superpower!")

# Derived class: FlyingHero
class FlyingHero(Superhero):
    def __init__(self, name, alias, power_level, flight_speed):
        super().__init__(name, alias, power_level)
        self.flight_speed = flight_speed

    def use_power(self):
        print(f"{self.alias} flies at {self.flight_speed} km/h! ✈️")

# Derived class: StrengthHero
class StrengthHero(Superhero):
    def __init__(self, name, alias, power_level, lifting_capacity):
        super().__init__(name, alias, power_level)
        self.lifting_capacity = lifting_capacity

    def use_power(self):
        print(f"{self.alias} lifts {self.lifting_capacity} tons! 💪")

# Create instances
hero1 = FlyingHero("Clark Kent", "Superman", 99, 3000)
hero2 = StrengthHero("Bruce Banner", "Hulk", 95, 100)

# Call methods
hero1.display_info()
hero1.use_power()
print()
hero2.display_info()
hero2.use_power()

# Base Vehicle class
class Vehicle:
    def move(self):
        print("The vehicle moves in some way.")

# Subclasses with different move() implementations
class Car(Vehicle):
    def move(self):
        print("Driving on the road 🚗")

class Plane(Vehicle):
    def move(self):
        print("Flying in the sky ✈️")

class Boat(Vehicle):
    def move(self):
        print("Sailing on the water ⛵")

# Demonstrate polymorphism
vehicles = [Car(), Plane(), Boat()]

for v in vehicles:
    v.move()
