class Car:
    wheels = 4           #class variable
    
    def __init__(self, make, model, year, color):
        self.make = make       #instance variable
        self.model = model     #instance variable
        self.year = year       #instance variable
        self.color= color      #instance variable
        
car_1 = Car("Chevy","Corvette",2021,"Blue")
car_2 = Car("Ford","Mustang",2022,"Red")
car_3 = Car("Eicher Motors","Royal Enfield",1901,"Red")

print(car_1.wheels,)  #prints default class variable value 
print(car_2.wheels)  #prints default class variable value

car_3.wheels = 2
print(car_3.wheels)  # explicitly changing a class variable in an OBJECT INSTANCE
print(Car.wheels)    # U dont need an object to access a class variale

# Making a change in class variable of Object instance Doesnt change it in the class
Car.wheels = 10 #This however change the class variable(Explicity change)
# This make changes to all instances of this class after it is executed
car_truck = Car("Very Big","truck", 2000,"For u")
print(Car.wheels)
print(car_truck.wheels)
