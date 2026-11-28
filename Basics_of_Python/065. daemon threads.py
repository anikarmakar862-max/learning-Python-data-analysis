# daemon thread = a thread that runs in the background, not important for program to run
#                 your program will not wait for daemon threads to complete before exiting
#                 non-daemon threads cannot normally be killed, stay alive until task is completed

#  ex - bacground tasks, garbage collection, waiting for input, long running processes

import threading
import time

def timer():
    print()
    count = 0
    while True:
        time.sleep(1)
        count += 1
        print("Logged In for:", count, " seconds")

daemon = threading.Thread(target=timer, args=(), daemon=True) # daemon thread
daemon.start()

# Can use daemon.setDaemon(True) -- but have to use it before running the thread
  
answer = input ("Do you wish to exit?") #Main Thread

# What this does is it waits for the timer thread to keep running
# even if the main thread is over.

# Need better understanding!!!