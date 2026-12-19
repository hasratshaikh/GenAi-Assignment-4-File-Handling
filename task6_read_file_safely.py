# Name: Hasrat Shaikh
# Task 6: Read File Safely

import os

# 1. Ask the user for a filename to open
filename = input("Enter the filename to open: ").strip()

# 2 & 3. Check if the file exists using os.path.exists()
if os.path.exists(filename):
    with open(filename, "r") as file:
        print("\n----- Contents of " + filename + " -----")
        print(file.read())
else:
    print("File not found. Please check the filename.")
