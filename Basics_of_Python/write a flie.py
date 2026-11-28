"""Syntax: with open('file_path','r') as file_name_in_program : 'r' -read, 'w'- write, 'a' -append(i.e add text)  """

text = "Good morning\nHave a nice day"
with open("E:\\Coding\\Python\\test files\\test2.txt",'w') as the_file:
    the_file.write(text)