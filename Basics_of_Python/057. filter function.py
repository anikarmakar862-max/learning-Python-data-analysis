# filter() =  creates a collection of elements from an iterable for which a function returns true
#
#SYNTAX:  filter(function, iterable)

friends = [("Alice", 30),
    ("Bob", 25),
    ("Charlie", 35),
    ("Diana", 28),
    ("Edward", 22),   # Chatgpt generated list  :D XD
    ("Fiona", 16),
    ("George", 15),
    ("Hannah", 17),
    ("Ian", 14),
    ("Jane", 12)
]

age = lambda data : data [1] >= 18  # filter function

adult_friends =  list(filter(age, friends)) # if only filter without list it will return a filter object
                                            # not sure what difference that makes(although both pprint normally)
for i in adult_friends:
    print (i)

