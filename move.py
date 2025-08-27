# --- Base class for anything that can move ---
class Mover:
    def __init__(self, name):
        self.name = name
    
    def move(self):
        pass   # to be overridden


# --- Vehicles ---
class Car(Mover):
    def move(self):
        print(f"{self.name} the Car is Driven ")

class Plane(Mover):
    def move(self):
        print(f"{self.name} the Plane is Flown ")


# --- Animals ---
class Dog(Mover):
    def move(self):
        print(f"{self.name} the Dog is Running ")

class Fish(Mover):
    def move(self):
        print(f"{self.name} the Fish is Swimming ")


# --- Example usage ---
things_that_move = [
    Car("Toyota"),
    Plane("Boeing"),
    Dog("Bingo"),
    Fish("Nemo")
]

for thing in things_that_move:
    thing.move()
