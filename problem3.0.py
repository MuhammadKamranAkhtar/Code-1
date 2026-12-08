import os

# List everything in a directory
path = "/"  # "." means the current directory; use any path you like
contents = os.listdir(path)

for item in contents:
    print(item)