# Scope = The region that a variable is recognized
#         A variable is only available from inside the region it is created.
#         A global and locally Scoped versions of a variable can be created.

name = "Bro"  # global variable avalilable inside and outside a function --global version--
def display_name():
    name = "Code"  # local variable --local version--
    print(name)

display_name()
print(name)

# Order  of use of Variable:  LEGB
#  L = Local
#  E = Enclosing
#  G = Global
#  B = Built-in

# The function resorts on using Lower Variable in this list if the
# Upper Variable is not available
# i.e if Local variable "name" is not available then the function uses Global Variable

# A "global" keyword can be used to create a global variable inside a function

def local():
    global x
    x = "You are Awesome"
local()  # Need to call the function or the "x" will be undefined although already decleared
print(x)