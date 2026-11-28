# Higher Order Function = a. funtion that either:
#                           1. accepts a function as argument
#                              OR
#                           2. returns a function
# In Python, functions are also treated as objects
"""Higher order function accepts function:  """

def loud(text):
    return text.upper() 

def quite(text):
    return text.lower()

def hello (func):   # Higher order function | accepts function as an argument
    text = func("Hello")
    print(text)

   

"""Higher order function returning a function:  """

def divisor(x):      # Higher order function | Returns dividend function
    def dividend(y): 
        
        return y/x
    
    return dividend

hello(loud)  # Can't use (paraentesis) since its like calling the fucn
hello(quite)  # We are passing the function name

divide =  divisor(2)
print (divide(10))