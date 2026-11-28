"""syntax: with open('file_path','r') as file_name_in_program : 'r' -read, 'w'- write, 'a' -append(i.e add text)  """
try:
    with open('E:\\Coding\\Python\\test files\\test.txt','r') as file1: # automatically closes the file after opening
        print(file1.read())    # reads the file
        print(file1.closed)    # manual check if the file is closed

except FileNotFoundError:
    print("That file was not found :(")