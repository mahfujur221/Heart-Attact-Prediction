class Animal:                               #Parents Class
    def __init__(self, name):
        self.name = name

    def make_sound(self):
        return f"{self.name} makes a sound."


class Dog(Animal):
    def make_sound(self):
        return f"{self.name} barks: Woof!"


class Cat(Animal):
    def make_sound(self):
        return f"{self.name} meows: Meow!"

# Main function
def main():
    # Creating objects
    dog = Dog("Buddy")
    cat = Cat("Whiskers")

    # Output
    print(dog.make_sound())
    print(cat.make_sound())

if __name__ == "__main__":
    main()
