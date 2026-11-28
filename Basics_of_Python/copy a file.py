## Three basic function in the shutil module. They are:
##  copyfile()  = copies content of a file
##  copy()      = copyfile() + permission mode  + destination can be a directory
##  copy2()     = copies metadata (file's creation and modifiction time)


import shutil

shutil.copyfile("E:\\Coding\\Python\\test files\\test.txt" , "E:\\Coding\\Python\\test files\\copyfile.txt")  # (source,destination)

## copy() & copy2() are same -  source,destination