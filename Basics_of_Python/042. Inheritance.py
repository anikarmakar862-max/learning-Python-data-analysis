# Inheritance:  Classes can inherit Attributes & Methods from Parent Class
#               Parent Class ------> Child Class/Sub Class
# Syntax (declaring a child):  "class Child_class_name(Parent_class_name): "

class Animal:
    
    alive = True

    def eat(self):
        print("This animal is eating")
    def sleep(self):
        print("This animal is sleeping")

class Rabbit(Animal):
    def jump(self):
        print("This Rabbit is Jumping")

class Fish(Animal):
    def swim(self):
        print("This Fish is swimming")

class Hawk(Animal):
    def fly(self):
        print("This Hawk is Flying")
        
"""                 ______> Rabbit (Child)
                   |
Animal(Parent) ____|______> Fish   (Child)
                   |
                   |_______> Hawk  (Child)
"""
# All the Child Classes/(Objects reacted from the child class) have access to the 
# Attributes and Methods of the Parent Class
rabbit = Rabbit()
fish = Fish()
hawk = Hawk() # btw when u apply () here u pass self unknowingly :)
print(Rabbit.alive)
fish.eat()
hawk.sleep()
