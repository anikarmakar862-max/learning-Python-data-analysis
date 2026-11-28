# Method Overriding = Allows a subclass(derived/child class) to provide
#                    its own implementation of a method having the same name

# Method signature : method name + parameters
# inorder to override u need to have the same signature
class Animal:
    
    def eat (self):
        print("This animal is eating")

class Rabbit(Animal):
    def eat(self):   # overriding the eat() method
        print("This rabbit is eating carrot")
        
rabbit = Rabbit()
rabbit.eat()
