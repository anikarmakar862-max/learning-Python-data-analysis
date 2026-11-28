# epoch(also pronounced epic) = a date and time 
# from which a computer measures system time

import time

print(time.ctime(0)) # this prints the epoch , which is a reference point
# what you add in .ctime() as argument will be added to the epoch. (in seconds)

print(time.time()) # returns current seconds since epoch

print (time.ctime(time.time())) # combined- shows current time and date

# Current date & time:

time_object = time.localtime()
# print(time_object)   #returns struct time object (u can uncomment)
# struct time object/time object contains various keyword arguments
# We can format time object by using " strftime(format, time_object): "
# u can checkout pythons offical docu.. for time module & strftime
local_time = time.strftime("%B %d %Y %H:%M:%S", time_object)
print(local_time)

# time_object = time.gmtime()  # for UTC time 
# but in this case assign it before local_time
time_string = " 20 April, 2020"
time_object2 = time.strp(time_string, "%d %B, %Y") 
# creates a time object from a time string and time format
print(time_object2)

# Time tuple:  asctime() - functon accepts tuple as time & creates string representation of time
# (year, month, day, hours, minutes, secs, day_of_week, day_of_the_year, dst)
time_tuple = (2020, 4, 20, 0, 0, 0, 0)
time_string = time.asctime(time_tuple)  # readable time string
print(time_string)

# similar to asctime() - mktime() -accepts tuple returns seconds since epoch

