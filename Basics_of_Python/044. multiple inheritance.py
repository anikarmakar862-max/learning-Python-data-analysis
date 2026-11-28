# Multiple Inheritance:  when a child class is derived from more
#                         than one parent class
                           
class Prey:
    def flee(self):
        print("This animal flees")

class Predator:
    
    def hunt(self):
        print("This animal is hunting")
        
class Rabbit(Prey):
    pass
class Hawk(Predator):
    pass
class Fish(Prey, Predator):  # inherits both Prey & Predator class
    pass

rabbit = Rabbit()
hawk = Hawk()
fish = Fish()

fish.flee()
fish.hunt()
