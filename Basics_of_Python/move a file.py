import os

source = "E:\\Coding\\Python\\test files\\test2.txt"
destination = "E:\\Coding\\Try Stuff\\test2.txt"  # You can also change the file name while moving here

print(type(destination))

try:
    if os.path.exists(destination):
        print("There is already a file there")
    else:
        os.replace(source,destination)
        print(source + " was moved")
except FileNotFoundError:
    print("That file does not exits")