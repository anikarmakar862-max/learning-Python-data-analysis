import os   # OS module

path1 = "E:\\Coding\\Python\\test.txt"
if os.path.exists(path1):  # os.path.exits is probably a method/function, returns true if exits
    print("That location exists")
    if os.path.isfile(path1):       #true if it is a file
        print("That is a file")
    elif os.path.isdir(path1):      #true if directory, false if file
        print("That is a directory")
else:
    print("That location doesn't exist")

print(os.path.isdir(path1))