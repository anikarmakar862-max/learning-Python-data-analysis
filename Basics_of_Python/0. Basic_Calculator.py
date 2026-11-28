#-------------------------------------------------------------------------------
# Name:        module2
# Purpose:
#
# Author:      user~1
#
# Created:     16-06-2023
# Copyright:   (c) user~1 2023
# Licence:     <your licence>
#-------------------------------------------------------------------------------

first = int(input ("Enter Your first Number "))

operator = input ("Enter the operation you Want to perform (+,-,*,/,%) ")

second = int(input ("Enter your second number "))

if operator == "+":
    print (first + second)
elif operator == "-":
    print (first - second)
elif operator == "*":
    print (first * second)
elif operator == "/":
    print (first / second)
elif operator == "%":
    print (first % second)
else:
    print("INVALID OPERATION")