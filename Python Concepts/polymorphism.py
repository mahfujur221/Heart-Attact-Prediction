# Base class
class Animal:
    def make_sound(self):
        raise NotImplementedError("Subclass must implement abstract method")

# Derived class for Dog
class Dog(Animal):
    def make_sound(self):
        return "Woof!"

# Derived class for Cat
class Cat(Animal):
    def make_sound(self):
        return "Meow!"

# Function to demonstrate polymorphism
def animal_sound(animal):
    print(animal.make_sound())

# Main function to demonstrate polymorphism
def main():
    # Creating objects of derived classes
    dog = Dog()
    cat = Cat()

    # Demonstrating polymorphism
    animal_sound(dog)
    animal_sound(cat)

if __name__ == "_main_":
    main()

