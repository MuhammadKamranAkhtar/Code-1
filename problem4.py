import os

# Select the choosen directory which you want to list
path = "."

# Use the os module to list the directory contents
contents = os.listdir(path)

# using for loop to print the contents of the directory
for item in contents:
    print(item)