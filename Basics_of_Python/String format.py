# str.format() = optional method that gives users more control when displayin output


animal ="cow"
items = "moon"
print("The {} jumped over the {}".format("cow","moon"))  # {} - at as placeholders
print("The {} jumped over the {}".format(animal,items))   # Work in order - positional argument(indexing = number)
print("The {1} jumped over the {0}".format(animal,items))  # inside the .format method is essentially a tuple
# so you can use indexing :)
# Keyword argument(Dictionary) can be used in .format method
print("Keyword Argument: The {animal2} jumped over the {items2}".format(animal2 = "cow",items2 = "moon"))


text = "A {guy} went to {place}"
print(text.format(guy="sailor",place="sea"))
# Since .format is positonal arg we have to use the Keywords in the placeholders in for indexing