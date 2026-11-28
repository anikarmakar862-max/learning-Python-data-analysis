#-------------------------------------------------------------------------------
# Name:        module1
# Purpose:
#
# Author:      user~1
#
# Created:     16-06-2023
# Copyright:   (c) user~1 2023
# Licence:     <your licence>
#-------------------------------------------------------------------------------

#Range is function that returns a sequence of numbers from 0 (zero) to the
#number previous to the number passed in the function.
#For example:

series = int(input("Enter a Number"))

print(range(series))
# Here range prints number from zero to the number enterd, but does not actually
# contain the last number(i.e, the number Entered)


# While loop:

i = 1                  # initialization
while i <= 5:          # condition
    print(i)           # Operation
    i += 1             # incrementation
                       # Where there is no incrementation condition it is
                       # called as infitite loop

#For Loops:

for item in range(5):
    print(item + 1)


