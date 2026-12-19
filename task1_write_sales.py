# Name: Hasrat Shaikh
# Task 1: Write Sales Records to a File

sales = [1200, 450, 980, 1500, 3000]

# Open in write mode and write each sale on a new line
with open("sales_data.txt", "w") as file:
    for sale in sales:
        file.write(str(sale) + "\n")

# File is closed automatically after the with block; reopen and print contents
print("Contents of sales_data.txt:")
with open("sales_data.txt", "r") as file:
    print(file.read())

# Extra (optional): write the data in comma-separated format
with open("sales_data_comma.txt", "w") as file:
    comma_line = ""
    for sale in sales:
        if comma_line != "":
            comma_line += ","
        comma_line += str(sale)
    file.write(comma_line + "\n")

print("Comma-separated file (sales_data_comma.txt):")
with open("sales_data_comma.txt", "r") as file:
    print(file.read())
