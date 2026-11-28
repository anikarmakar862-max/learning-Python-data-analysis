# Return statement = Function send value/object back to the CALLER
#                    Called as RETURN VALUE

def multiply (number1,number2):
    result = number1* number2
    return result

print(multiply(50,50))


#Keyword Arguments = arguments preceded(come in front) by an identifier when we pass them to a function
#               The order of the arguments doesn't matter, unlike positional arguments
#               Python knows the name of the arguments that our functions recieves

def hello(first, middle, last):  # Here first, middle, last are Parameters
    print("Hello "+first+" "+middle+" "+last)

hello(last="Code",middle="Dude",first="Bro") # Arguments preceded by identifiers
#Here last, middle, first are identifiers
