#-------------------------------------------------------------------------------
# Name:        module1
# Purpose:
#
# Author:      user~1
#
# Created:     15-06-2023
# Copyright:   (c) user~1 2023
# Licence:     <your licence>
#-------------------------------------------------------------------------------

# logical operators

print(2 > 3 or 2 > 1) # OR operator - prints true when any one is true

print(3 > 2 and 2 > 6) # AND operator - prints true only when both are true

print(not 3 > 2) # NOT operator - prints the opposite as the answer

# if else statement:

age = int(input("Enter Your age"))

if age >= 18:
    print("You can vote")
elif age < 18 and age > 9:

    print("You can't vote. You are a teenager")

else:
    print("Your are child")

