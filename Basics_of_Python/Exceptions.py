"""Exceptions = events detected during execution that interrupt the flow
               of a program"""
# Exception handeling help to prevent errors to interrupt the flow of the
# program

try:      # try block used to test for exception, if it occurs except block is executed
    numerator = int(input("Enter a number to divide: "))
    denominator = int(input("Enter a number to divide by: "))
    result = numerator / denominator
    print(result)
except ZeroDivisionError as e:       # except block, Syntax: except exceptiontype
    print(e)
    print("Can't divide by zero :(")

except ValueError as e:         # storing the value error in e
    print(e)
    print("Enter only number: ")
