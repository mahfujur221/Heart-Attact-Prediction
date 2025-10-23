# Basic Function
def greet(name):
    return f"Hello, {name}!"

# Encapsulation: Using a class to encapsulate data and methods
class Animal:
    def __init__(self, name, sound):
        self.name = name  # Private attribute
        self.sound = sound  # Private attribute

    def make_sound(self):
        return f"{self.name} says {self.sound}"

    # Getter for name
    def get_name(self):
        return self.name

    # Setter for name
    def set_name(self, name):
        self.name = name

# Polymorphism: Method Overriding
class Dog(Animal):
    def make_sound(self):
        return f"{self.get_name()} barks: Woof!"

class Cat(Animal):
    def make_sound(self):
        return f"{self.get_name()} meows: Meow!"

# Input/Output
def main():
    # Input from user
    animal_type = input("Enter the type of animal (dog/cat): ").strip().lower()
    name = input("Enter the name of the animal: ")

    if animal_type == "dog":
        animal = Dog(name, "Woof")
    elif animal_type == "cat":
        animal = Cat(name, "Meow")
    else:
        print("Unknown animal type")
        return

    # Output the sound
    print(animal.make_sound())

# Data Input: Reading data from a file
def read_data(file_path):
    with open(file_path, 'r') as file:
        data = file.read()
    return data

# Data Output: Writing data to a file
def write_data(file_path, data):
    with open(file_path, 'w') as file:
        file.write(data)

# Class and Object Creation
if __name__ == "__main__":
    # Creating objects and demonstrating encapsulation
    dog = Dog("Buddy", "Woof")
    cat = Cat("Whiskers", "Meow")

    # Output their sounds
    print(dog.make_sound())
    print(cat.make_sound())

    # Using input/output functions
    main()

    # Reading from and writing to a file
    file_path = "data.txt"
    data = "This is some sample data."
    write_data(file_path, data)
    print("Data written to file.")

    read_content = read_data(file_path)
    print("Data read from file:")
    print(read_content)
