# Python Multiprocessing

# Multiprocessing = running tasks in parallel on different cpu cores, bypasses GIL used for
#                   better for cpu bound tasks (heavy cpu usage)

from multiprocessing import Process, cpu_count                        
import time

def main():
    print("Hello!")
    
if __name__ == 'main':   # important for windows
    main()

