# dictionary comprehention = create dictionaries using an expression
#                           can replace for loops and certain lambda functions

# dictionary = {key: expression for (key,value) in iterable  if conditional}
# dictionary = {key: (if/else) for (key,value) in iterable}

cities_in_F = {'New York': 86,
               'Boston': 68,
               'Chicago': 86,
               'Los Angeles': 65,
               'New Delhi': 93}

cities_in_C = {key: round((value-32)*(5/9)) for (key,value) in cities_in_F.items()}
# needs .items in the end because it is a dictionary

print(cities_in_C)
print()

weather = {'New York': "snowing",
           'Boston': "sunny",
           'Chicago': "cloudy",
           'Los Angeles': "sunny",
           'New Delhi': "sunny"}

sunny_weather = {key:value for (key,value) in weather.items() if value == "sunny"}
print(sunny_weather)
print()
Warm_Cold = {key: "Warm" if value >= 40 else "Cold" for (key,value) in cities_in_F.items()}
# appl`y expression of if before writing "if"
print (Warm_Cold)
print()
# can also use a function in place of if else
#  dictionary = {key: function for(key,value) in iterable}

def check_temp(value):
    if value >= 70:
        return "HOT"
    elif 69>= value >= 40:
        return "WARM"
    else:
        return "COLD"
    
desc_cities = {key: check_temp(value) for (key,value) in cities_in_F.items()}
print (desc_cities)

