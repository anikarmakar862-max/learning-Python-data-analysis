#               Multi-level Inharitance
# When a derived (child) class inherits another derived (child) class
# There is no limit to the number of levels of inheritance in Python

class Organism:
    alive = True
    
class Animal(Organism):
    
    def eat(self):
        print("This animal is eating")

class Dog(Animal):  # It Inherits everything from class Animal & class Organism
    
    def bark(self):
        print("This dog is barking")

dog = Dog()
print(dog.alive)
dog.eat()
dog.bark()