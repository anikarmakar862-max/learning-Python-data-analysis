# Objects as arguments

class Car:
    color = None
    
class Motorcycle:
    color = None
    
def change_color(car_bike_object, color_recieved):   # object parameter
    car_bike_object.color = color_recieved
    
car_1 = Car()
car_2 = Car()
car_3 = Car()
bike = Motorcycle()

change_color(car_1,"red")    # car_1 object as argument
change_color(car_2,"blue")   # car_2 object as agrument
change_color(car_3,"green")  # car_3 object as argument
change_color(bike, "black")  # bike object as argument

print("car_1: " + car_1.color.upper())
print("car_2: " + car_2.color.upper())
print("car_3: " + car_3.color.upper())
print("bike:  " + bike.color.upper())