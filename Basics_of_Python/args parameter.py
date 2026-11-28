# *args = parameters that will pack all arguments into a tuple
#         Useful so that a function can accept a varying amount of arguments
#    Here  '*' is most important, u can name the args parameter anything you want

#        syntax def function (* args_parameter_name)
def add(*numbers):
    sum = 0
    for i in numbers:
        sum += i
    return sum

print(add(1,2,3,4,5,6))