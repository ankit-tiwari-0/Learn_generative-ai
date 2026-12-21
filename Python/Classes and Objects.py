# Classes and Objects in Python
 # clsass is a blueprint for creating objects. An object is an instance of a class. 
 # Classes encapsulate data for the object and methods to manipulate that data.

class Dog:
    # Class Attribute
    species = "Canis familiaris"

    # Initializer / Instance Attributes are defined in the __init__ method, which is called when an object is created.
    def __init__(self, name, age):
        self.name = name
        self.age = age

    # Instance Method functions defined inside a class that operate on instances of the class. They can access and modify the object's attributes.
    def description(self):
        return f"{self.name} is {self.age} years old"

    # Another Instance Method
    def speak(self, sound):
        return f"{self.name} says {sound}"

    # objects are created by calling the class as if it were a function, passing the arguments that the __init__ method requires.
# Creating Objects  
dog1 = Dog("Buddy", 3)
dog2 = Dog("Lucy", 5)

print(dog1.description())
print(dog2.description())

print(dog1.speak("Woof!"))
print(dog2.speak("Meow!"))

    
    