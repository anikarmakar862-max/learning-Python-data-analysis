# Set is collection which is UNORDERD and UNINDEXED, No duplicate
#                                              values are allowed

utensils ={"fork", "spoon", "knife", "knife"}
utensils2 ={"fork", "spoon", "knife", "knife"}
dishes = {"bowl", "plate", "cup"}
print(utensils)
# if u copy one element more than once the for loop will only print it once, ie.. stored only once

#Set is faster than List in cheaking elements
# A bunch of methods can be used with sets

utensils.add("napkin")
utensils.remove("spoon")
dishes.update(utensils2)  #addes the later to the former

print("UTENSILS:")
for x in utensils:
    print (x)    # since unordered everytime we run
                 # we will see different order
print("DISHES:")
for y in dishes:
    print(y, end=" ")

print() #for separate line

dress ={"shirt", "tshirt", "pants", "tie"}
other = {"belt", "watch", "shoe"}
ready = dress.union(other)
for z in ready:
    print(z, end=" ")
# difference and intersection(similarities) are also usefull methods

