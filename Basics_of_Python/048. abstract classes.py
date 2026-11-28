# Abstract class = Prevents a user form creating an object of that class
# comples a user to override abstract methods in a child class

# Abstract class = a class which contains one or more abstract methods.
# abstract method = a method that has a declaration but no implementation

from abc import ABC, abstractmethod  # ABC = Abstract Based Class

class Vehicle(ABC):  #Vehicle class inherits from ABC class
    
    @abstractmethod  #decorator
    def go (self):
        pass
    @abstractmethod
    def stop(self):
        pass

class Car(Vehicle):
    
    def go (self):       # method overriding
        print("You drive the car")
    def stop(self):
        print("This car is stopped")    
        
class Motorbike(Vehicle):
    
    def go (self):       # method overriding
        print("You ride the motorcycle")
        
        
try:
    vehicle = Vehicle()
    motobike = Motorbike() # cant initialize an child object without method overriding the abstact method
except TypeError:
    print("Can't instantiate abstract class Vehicle with abstract method go & stop")

car = Car()
car.go()
car.stop()
 
 