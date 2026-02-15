# Write a python program to print the contents of a directory using the os module.
# Search online for the function which does that.

import os

# Specify the directory path
directory_path = '/Asha'

# Use os.scandir() to get an iterator of os.DirEntry objects
with os.scandir(directory_path) as entries:
    for entry in entries:
        if entry.is_file():
            print(f'File: {entry.name}')
        elif entry.is_dir():
            print(f'Directory: {entry.name}')
