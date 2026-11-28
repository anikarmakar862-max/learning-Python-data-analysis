# str.format() padding

name = "Animesh"

print("Hello, my name is {:10} Nice to meet you".format(name)) #default on right
print("Hello, my name is {:<10} Nice to meet you".format(name)) # padding on right
print("Hello, my name is {:>10} Nice to meet you".format(name)) #padding on left
print("Hello, my name is {:^10} Nice to meet you".format(name)) #centre alignment

text = "A{guy:>10} went to the{place:>10}"
print(text.format(guy="sailor",place="sea"))

#padding includes the characters of the strings
# i.e if sting = 5 characters , padding = 10 then total space = 5 (10-5)

pi = 3.14159

print("The number pi is {:2f}".format(pi))  # 2f = two floating point number