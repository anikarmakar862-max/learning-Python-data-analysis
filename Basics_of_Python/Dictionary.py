# Dictionary = A changeable, unordered collection of unique KEY:VALUE pairs
#             Fast because they use hashing, allow us to access a vlaue quickly

capital = {'USA' : 'Wasington DC',   # use single colon, Format KEY : VALUE
            'India' : 'New Delhi',    # Data type doesn't matter
            'China' : 'Bejing',
            'Russia' : 'Moscow'}
print(capital['Russia'])      # Enter the key value , indexing doesnt work
print(capital.get('Germany')) # This method is good to check if the Key exists

# with out any error print(capital['Germany']) will give KeyError

#Methods

print(capital.keys())
print(capital.values())
print(capital.items())

print()
print()

capital.update({'Germay':'Berlin'})

for x in capital:
    print(x)

# .pop('KEY')  removes the key along with the value
# .clear()     clears the complete dictionary