# Name: Hasrat Shaikh
# Task 4: Generate Summary Report from File
# (Run task1_write_sales.py first so sales_data.txt exists)

sales = []

# 1 & 2. Read all sales values and convert them to integers
with open("sales_data.txt", "r") as file:
    for line in file:
        line = line.strip()
        if line != "":
            sales.append(int(line))

# 3. Calculate and print the summary
total_sales = sum(sales)
highest_sale = max(sales)
lowest_sale = min(sales)
average_sale = total_sales / len(sales)

print("----- Sales Summary Report -----")
print("Total Sales  :", total_sales)
print("Highest Sale :", highest_sale)
print("Lowest Sale  :", lowest_sale)
print("Average Sale :", average_sale)
