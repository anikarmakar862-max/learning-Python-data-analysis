# Tuples are collection which are ordred and unchangable.
#             Used to group together related data

student = ("animesh", 22, "male")

print(student)
print(student.count("animesh"))
print(student.index("male"))

for x in student: #can not use range for tuples
    print(x)