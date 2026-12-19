# Name: Hasrat Shaikh
# Task 3: Append New Sales
# (Run task1_write_sales.py first so sales_data.txt exists)

new_sales = [5000, 2500, 1700]

# 1. Append the new sales using append mode
with open("sales_data.txt", "a") as file:
    for sale in new_sales:
        file.write(str(sale) + "\n")

# 2. Reopen and print the entire updated file
print("Updated sales_data.txt:")
with open("sales_data.txt", "r") as file:
    print(file.read())

# Extra (optional): print total number of lines after appending
with open("sales_data.txt", "r") as file:
    lines = file.readlines()
print("Total number of lines:", len(lines))
