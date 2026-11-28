# walrus operator  :=

# new to python 3.8
# assignment expression aka walrus operator 
# assigns values to variables as part of a larger expression

print(happy := True) # happy is assigned and used in one expression

foods = []

while (food := input("What food do you like?: ")) != "quit":
    foods.append(food)

for i in foods:
    print(i)
# Without Walrus operator: 

# while True:
#       food = input("What food do you like?: ")
#       if food =="quit"
#           break
#       food.append(foods)


# I tried to print the list after using:
#while food := input("What food do you like?: ") != "quit":
#    foods.append(foods)
#for i in foods:
#   print(i)

#This only printed True 
# Chatgpt says !=(comparison operator) have higher procedence than Walrus Operator
# So it saves boolean value in the list

# Correct : while (food := input("What Food do you like?: ")) != quit:
#                 ~                                         ~
