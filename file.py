# Opening a File
file = open("sample.txt", "r")

# Reading the File
file = open("sample.txt", "r")
print(file.read())

# Read One line
file = open("sample.txt", "r")
print(file.readline())

# Reading all lines as a list
file = open("sample.txt", "r")
print(file.readlines())

# Read line by line
file = open("sample.txt", "r")
for line in file:
    print(line)

# Writing to a File
file = open("sample.txt", "w")
file.write("File Handling")

# Appending Data
file = open("sample.txt", "a")
file.write("\nWelcome")

# Creating a File
file = open("file new.txt", "x")

# Display Current Position
print(file.tell())

# Move pointer
file.seek(0)

# checking the File Existence
import os

if os.path.exists("sample.txt"):
    print("File exists")
else:
    print("File not found")
file.close()

# Rename a File
import os

os.rename("sample.txt", "first.txt")

# Check File Size
import os
file = open("first.txt", "r")
print(os.path.getsize("first.txt"))

# Exception Handling
try:
    file = open("first.txt", "r")
    print(file.read())
except FileNotFoundError:
    print("File not found")
finally:
    print("Done")

#Copying File Contents
with open("first.txt", "r") as source:
    data = source.read()

with open("destination.txt", "w") as dest:
    dest.write(data)

#Closing a File
file.close()