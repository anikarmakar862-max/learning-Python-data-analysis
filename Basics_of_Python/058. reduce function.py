# reduce() = apply a function to an iterable and reduce it to a single cumulative value
#            performs function on first two elements and repeats process until 1 value remains
# Kind of like recycling elements in an iterable until a single value remains

# cumulative = increasing value of totals
# SYNTAX:  reduce (function, iterable)

import functools 
letter = ["H","E","L","L","O"]  #reduce all elements into one value

word = functools.reduce(lambda x,y:x + y , letter)
# We apply x + y expression on first two elements then we repeat the process

print(word)
 
number = [ 5, 4, 3, 2, 1]

factorial = functools.reduce(lambda x,y: x * y, number)

print(factorial) 