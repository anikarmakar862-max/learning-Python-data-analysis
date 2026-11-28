# sort() method = used with lists
# sort() function =  used with iterables

students = ["Squidwar", "Sandy", "Patricks", "Spongeboob", "Mr Krabs"]

#alphabetical:

students.sort() # if: sort(reverse=True) then: this reverse the order alphabetically
               # SORT METHOD : only works with lists
for i in students:
    print(i, end= ", ")
print()    

students_2 = ["Doremon","Pikachu","Oggy","Shin-chan","Tom","Jerry","Mr Bean"]   
sorted_students = sorted(students_2) # SORTED FUNCTION : works with any iterables

for j in sorted_students:
    print(j, end=", ")
print()

students_3 = [("Squidwar", "F", 60),           # List of tuples
              ("Sandy", "A", 33),      #  You have sort by name, grade and age
              ("Patricks", "D", 36),   # This resembles a spreadsheet, Col1= name, Col2 = grade, Col3 = marks
              ("Spongebob","B", 20),
              ("Mr Krabs", "C", 78)]

its_grade = lambda grades : grades[1]   # Since index [0] is name
students_3.sort(key= its_grade)   # its_grade is a function object| can use ,reverse=True

for k in students_3:
    print (k)

age = lambda ages:ages[2]
students_3.sort(key= age,reverse=True)

for l in students_3:
    print(l)