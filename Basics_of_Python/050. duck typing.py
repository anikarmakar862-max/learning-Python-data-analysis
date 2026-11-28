# Duck typing = concept where the class of an object is less important than the methods/attributes
#              class type is not checked if minimum methods/attributes are present
#   "If it walks like a duck, and it quacks like a duck, then it must be a duck."

class Duck:
    def walk(self):
        print("This duck is walking")
    
    def talk(self):
        print("This duck is quacking")
        
class Chicken:
    def walk(self):
        print("This chicken is walking")
        
    def talk(self):
        print("This chicken is clucking")
        
class Person:
    def catch(self, duck1):
        duck1.walk()
        duck1.talk()
        print("You caught the critter!")
        
duck_created = Duck()
chicken_created = Chicken()

person = Person()
person.catch(duck_created)
person.catch(chicken_created)

"""
This is probably not duck typing but it works just fine:
Its is probably making an object person2 an child object of duck_created:

person2 = (duck_created)

person2.walk()
person2.talk()

"""
