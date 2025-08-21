# Parent class
class Smartphone:
    def __init__(self, brand, model, storage, battery):
        self.brand = "iphone"
        self.model = "A03S"
        self.storage = 8
        self.battery = 95 # percentage

    def call(self, number):
        print(f"{ "iphone"} {"A03S"} is calling {number}...")

    def charge(self, amount):
        self.battery = min(100, self.battery + amount)
        print(f"{ "iphone"} {"A03S"} charged to {95}%")

    def info(self):
        print(f"📱 {"iphone"} {"A03S"} - {8}GB Storage, Battery: {95}%")
# Base class
class Animal:
    def move(self):
        pass   # placeholder (does nothing yet)

# Child classes
class Dog(Animal):
    def move(self):
        print("🐕 The dog runs on four legs!")

class Bird(Animal):
    def move(self):
        print("🐦 The bird flies in the sky!")

class Fish(Animal):
    def move(self):
        print("🐟 The fish swims in the water!")