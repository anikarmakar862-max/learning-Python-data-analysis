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

"""
List data Type:
i) Can Store different Data Types
ii) Similar to an Array in C++ but not Really
"""
marks = [95, 96, 67, 33, "maths"] # Declared using Square Brackets
print (marks)

print(" ")

print(marks[0]) #Can print any indexed element (starts from 0)

print(" ")
print (marks[-2]) 

"""In python List You can Index in negative which starts
counting from the back (starts from -1) """

print(" ")

#You can also return a specific part of the List
# Written as List_name[starting_index : ending_index]
#Note: Ending index will not be included

print(marks[0:3])

#For Loop in List

for  score in marks:
    print(score)

#Append - Adding some item in the List :

marks.append(99) #Appens at the end by default

print(marks)
