# thread = a flow of execution. Seperate order of instruction
#         However each thread a turn running to achieve concurrency(concurrently but NOT TRULY in parallel)
#         GIL = (gobal interpreter lock)
#         allows only one thread to hold the control of the Python interpreter at any one time


# cpu bound = program/task spends most of it's time waiting for internal events (CPU Intensive)
#             use Multiprocessing

# io bound = program/task spends most of it's time waiting for external events (user input, web scraping)
#            use Multithreading
import threading
import time

def eat_breakfast():
    time.sleep(3)
    print("Breakfast Complete")
    
def drink_coffee():
    time.sleep(5)
    print("Coffee Complete")

def study():
    time.sleep(6)
    print("Study Complete")

# eat_breakfast()
# drink_coffee()
# study()
eat_thread = threading.Thread(target=eat_breakfast, args=())
drink_thread = threading.Thread(target=drink_coffee, args=())
study_thread = threading.Thread(target=study, args=())

eat_thread.start()
drink_thread.start()
study_thread.start()

# Thread synchronization: Calling thread(main thread) wait around for another thread to finish
eat_thread.join()
drink_thread.join()
study_thread.join()
# Main Thread waits until these threads are finished.

print (threading.active_count()) # returns no. of active threads
print (threading.enumerate()) # list of threads running
print(time.perf_counter()) # how long does it takes for calling thread(MainThread in this case) to complete
# Main thread keeps working and will print this before the program ends
