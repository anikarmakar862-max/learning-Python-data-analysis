## OOPS:   An Object is an instance of a Class
#  Attributes = what an object is or has = Variables
#  Methods    = what an object can do    = Functions
## a Class is a blueprint for making Object

class Car:     # naming convention: starts with a acpital letter

    def __init__(self, make, model, year, color): # construtor method  - dont need to pass self while calling
        self.make1 = make  # we recieve "make" argument and pass it to "self.make1" attribute
        self.model1 = model
        self.year1 = year
        self.color1 = color
        self.real_color = "grey"

    def drive(self):
        print("This car is driving")

    def stop(self):
        print("This car is stopped")

car1 = Car("Tesla", "Cybertruck", 2019, "white") # calling the Car class to make an object car1
car2 = Car("Ford", "Mustang", 2022, "Red")
print(car1.make1)     # This is how you call the attributes
print(car1.model1)    # object_name.attribute  = self.attribute named in __init__
print(car1.year1)
print(car1.color1)    # for attribute we do not use () at the end
print(car1.real_color)

print()
car1.drive()   # for methods we use () at the end
car1.stop()
print("----------------------")

print(car2.make1)
print(car2.model1)
print(car2.year1)
print(car2.color1)
car2.real_color = "Black" # explicitly changing an attribute
print(car2.real_color)

print()
car2.drive()
car2.stop()
