# zip(*iterables) = aggregates elements from two or more iterables
#              creates a zip object with paired elements stored in tuples for each elements

usernames = ["Dude", "Bro", "Mister"]
passwords = ["p@ssword", "abc123", "guest"]

users = zip(usernames, passwords)  # makes pairs and makes it into a tuple

for i in users:
    print(i)
    
    
