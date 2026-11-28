# map() = applies a function to each items in an iterables (lists, tuples, etc)
#
#SYNTAX:  map(function, iterables)

store = [("shirt", 20.00),
       ("pants", 25.00),
       ("jackets", 50.00),
       ("socks", 10.00)]

to_euros = lambda data: (data[0], data[1]*0.82)
to_rupees = lambda data: (data[0], data[1]*83.58)

store_euros = map(to_euros,store)
print("To Euros:")
for i in store_euros:
    print(i)
 
print()   
    
store_rupees = map(to_rupees,store)
print("To rupees:")
for i in store_rupees:
    print(i)
    
    