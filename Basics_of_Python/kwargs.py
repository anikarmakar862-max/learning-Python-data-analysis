# ** kwargs = parameters that will pack all arguments into a dictionary (Key:Value) (Keyword Arguments)
#             use full so that a function can accept a varying amount of KEYWAORD ARGUMENTS
#     Syntax = def functon(**kwargs_name)

def hello(**kwargs):
    print("Hello " + kwargs['first'] + " " + kwargs['middle'] + " " +  kwargs['last'])
    print()
    for key,value in kwargs.items():
        print(value, end=" ")

hello(first = "Bro", middle =  "Dude", last = "Code") #These are keyword arguments