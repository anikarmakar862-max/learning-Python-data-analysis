# Pseudo random numbers
import random  # Random module

x = random.randint(1,6) # randint method = random interger
y = random.random()    # random method generate random floating no. by default


myList = ['rock','paper','scissor']
z = random.choice(myList)          #choice method

cards = [1,2,3,4,5,6,7,8,9,"J","Q","K","A"]
random.shuffle(cards)                     # Shuffle method
print(x)
print(y)
print(z)
print(cards)