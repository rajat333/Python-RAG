class Car:
    def __init__(self, brand, model, year):
       self.brand = brand
       self.model = model
       self.year = year

new_car = Car("Toyota", "Camry", 2020)
print(new_car)  

# Dir function returns a list of attributes and methods of any object (functions, variables, etc.)
print(dir(new_car))


# Abstract Base Classes (ABCs) are a form of interface checking more strict than individual hasattr() checks for particular methods. In Python, they are defined in the abc module. ABCs allow you to define a set of methods that must be created within any child classes built from the abstract base class. A class that contains one or more abstract methods is called an abstract class.
from abc import ABC, abstractmethod

# Abstract Base Class used to define the interface for vehicles
class Vehicle:
    def __init__(self, brand, model):
        self.brand = brand
        self.model = model

    @abstractmethod
    def start_engine(self):
        pass

class Car(Vehicle):
    def start_engine(self):
        return f"The engine of the {self.brand} {self.model} is starting."

    def stop_engine(self):
        return f"The engine of the {self.brand} {self.model} is stopping."  

class Motorcycle(Vehicle):
    def start_engine(self):
        return f"The engine of the {self.brand} {self.model} is starting."

    def stop_engine(self):
        return f"The engine of the {self.brand} {self.model} is stopping."  

car = Car("Toyota", "Camry")
print(car.start_engine())  # Output: The engine of the Toyota Camry is starting.
motorcycle = Motorcycle("Honda", "CBR500R")
print(motorcycle.start_engine())  # Output: The engine of the Honda CBR500R is starting.

# Protected and Private Members in Python
# In Python, protected members are indicated by a single underscore prefix (e.g., _protected_member), while private members are indicated by a double underscore prefix (e.g., __private_member).
# Protected members can be accessed within the class and its subclasses, while private members are intended to be inaccessible from outside the class. However, Python does not enforce strict access control, and these conventions are primarily for indicating the intended usage of the members.

# Example of protected and private members in Python
# Encapsulation is one of the fundamental principles of object-oriented programming (OOP). 
# It refers to the bundling of data (attributes) and methods (functions) that operate on that data 
# into a single unit, typically a class. 
# Encapsulation helps to hide the internal state of an object and restrict direct access 
# to its attributes, promoting data integrity and security.

class Example:
    def __init__(self):
        self._protected_member = "This is a protected member."
        self.__private_member = "This is a private member."

    def get_private_member(self):
        return self.__private_member

    def set_private_member(self, value):
        self.__private_member = value

# Protected members can be accessed directly, but it's a convention to indicate that they should not be accessed from outside the class.
    def get_protected_member(self):
        return self._protected_member

# Protected members can be accessed from Derived classes, but private members cannot be accessed directly from outside the class.

new_example = Example()
# print(new_example.__private_member)  # Output: This is a private member.
print(new_example.get_protected_member())  # Output: This is a protected member.
print(new_example.get_private_member())  # Output: This is a private member.    



# Abstraction vs Encapsulation in Python
# Abstraction is the concept of hiding the complex implementation details and showing only the essential features of an object. It allows the user to interact with the object at a higher level without needing to understand
# the underlying complexity. In Python, abstraction can be achieved using abstract classes and interfaces.

class AbstractVehicle(ABC):
    @abstractmethod
    def start_engine(self):
        pass

    @abstractmethod
    def stop_engine(self):
        pass

class ConcreteCar(AbstractVehicle): 
    def start_engine(self):
        return "The car engine is starting."

    def stop_engine(self):
        return "The car engine is stopping."    