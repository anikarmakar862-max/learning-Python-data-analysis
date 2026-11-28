def hello():
    print("Hello")

print(hello) # returns the memory address of the function

hi = hello # no paranenthesis | Works like an alias

print(hi)  # hi points to memory address of hello

hi()

say = print   

say("Bro you can replace 'print' function with 'say'")



