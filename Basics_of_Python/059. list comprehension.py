# list comprehension = a way to create a new list with less syntax
#                      can mimic certain lambda functions, easier to read

# SYNTAX:          list = [expression for(loop) items in iterable if condition]

# SYNTAX:          list = [expression (if/else) for(loop) items in iterable]

squares = [i * i for i in range(1,11)] # 11 is exclusive

print(squares)

students = [100, 90, 80, 70, 60, 50, 40, 30, 0]

passed_students = [i if i >=50 else "FAILED" for i in students]

print (passed_students)