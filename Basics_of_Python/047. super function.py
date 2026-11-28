# super() = Function used to give access to the methods of a parent class
#           Returns a temporary object of a parent class when used

# Can be used to access to any method of the Parent class 
class Polygon:
    
    def __init__(self, length, width):
        self.length = length
        self.width = width

class Rectangle (Polygon):
    
    def __init__(self, length, width):
        super().__init__(length,width)  # gives access to __init__ method of parent class
        
    def area(self):
        return self.length * self.width

class Cuboide (Polygon):
    
    def __init__(self, length, width, height):
        super().__init__(length,width) # gives access to __init__ method of parent class
        self.height = height
    
    def volume(self):
       return self.length * self.width * self.height
   
rectangle = Rectangle(4,5)
box = Cuboide(6,5,4)
print(rectangle.area())
print(box.volume())


# Note : In case of Multiple Inheritance -
#  super function uses MRO (Method Resolution Order):
# The order of parent classes in the class definition (C(A, B)) determines the MRO.
# Example:
"""class A:
        def __init__(self):
            pass
    class B:
        def __init__(self):
            pass
    class(A,B):
        def __init__(self):
            super().__init__()"""
            
# You can use this for more control:
"""
class C(A,B):
    def __init__(self):
        A.__init__(self)  # Call A's constructor explicitly
        B.__init__(self)  # Call B's constructor explicitly
"""
       