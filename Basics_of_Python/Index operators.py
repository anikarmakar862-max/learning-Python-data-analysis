# index operator [] = gives access to a sequence's element
# includes but not limited to - strings, list, tuples

name = "animesh KARMAKAR" # string
if(name[0].islower()):
    name = name.capitalize()

print(name)

first_name = name[0:3].upper() # creates a substring, [i:j]- range
last_name = name[8:].lower()
last_character = name[-1]      # negetive indexing

print(first_name)
print(last_name)
print(last_character)