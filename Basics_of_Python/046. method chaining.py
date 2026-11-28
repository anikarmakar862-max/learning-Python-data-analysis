#  Method chaining = calling multiple methods sequentially 
#               each call performs an action on the same object & returns "self"

class Car:
    def turn_on(self):
        print("You start the engine")
        return self  # u absolutly need to return self for method chaining
                     # so that after calling a method it returns self ie the object
                     # so that the next method can keep working on the same object
    
    def drive(self):
        print("You drive the car")
        return self
    
    def brake(self):
        print("You step on the brakes")
        return self
    
    def  turn_off(self):
        print("You turn off the engine")
        return self

bugatti = Car()

bugatti.turn_on()\
       .drive()\
       .brake()\
       .turn_off()
#alertnatively :    bugatti.turn_on().drive().brake().turn_off

# "\" - is line continuation character| cannot apply space or any character after "\"

# working:
        
# bugatti.turn_on()
#    |
#    |___>returns 'self' ie> bugatti.drive()
#                          |_____> bugatti.brake()
#                                   |____________> bugatti.turn_off()
