import os
import shutil

path = "E:\\Coding\\Python\\test files\\empty.txt"
dirpath = "E:\Coding\Python\\test files\\empty_folder"
nonemptypath = "E:\\\Coding\Python\\test files\\non_empty_folder"
try:
    os.remove(path)    # For deleting File

    os.removedirs(dirpath)
# For deleting Empty folder only # Can also use os.rmdir()

    shutil.rmtree(nonemptypath)
# Dangerous: Remove non empty folder: remove tree

except FileNotFoundError:
    print("That file was not found")
except OSError:
    print("You can not delete that using that function") # For trying to delete non empty folder
except PermissionError:
    print("You do not have permission to delete that")