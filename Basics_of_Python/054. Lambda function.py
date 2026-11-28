## lambda function = function written in 1 line using lambda keyword
#                   accepts any number of arguments, but only has one expression
#                (useful if needed for a short period of time, throw-away)

# SYNTAX:  lambda parameters: expression

#   def double(x):
#       return x * 2   ---------------->

double = lambda x : x * 2   # function object is stored in double
multiply = lambda y, z: y * z   #i think this uses function as variable
print(double(10)) 
print(multiply(5,6))

full_name = lambda first_name, last_name: first_name + " " + last_name

print (full_name("Animesh", "Karmakar"))
age_check = lambda age: "Adult" if age >= 18 else False
print(age_check(18))
