# Name: Hasrat Shaikh
# Task 2: Read File in Different Ways
# (Run task1_write_sales.py first so sales_data.txt exists)

# 1. Read the entire file using read()
print("1. Using read():")
with open("sales_data.txt", "r") as file:
    content = file.read()
    print(content)

# 2. Read the first line using readline()
print("2. First line using readline():")
with open("sales_data.txt", "r") as file:
    first_line = file.readline()
    print(first_line.strip())          # strip() removes the newline character

# 3. Read all lines using readlines() and convert to a list of integers
print("3. All lines as integers using readlines():")
with open("sales_data.txt", "r") as file:
    lines = file.readlines()

sales_list = []
for line in lines:
    line = line.strip()                # cleanup newline characters
    if line != "":
        sales_list.append(int(line))

print(sales_list)
