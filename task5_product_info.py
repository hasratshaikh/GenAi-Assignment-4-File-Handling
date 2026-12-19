# Name: Hasrat Shaikh
# Task 5: Create Product Info File (User Input)

products = []
prices = []

# 1. Ask the user for 3 product names and their prices
for i in range(1, 4):
    name = input("Enter name of product " + str(i) + ": ").strip()
    price = input("Enter price of " + name + ": ").strip()
    while not price.replace(".", "", 1).isdigit():
        print("Invalid price. Please enter a number.")
        price = input("Enter price of " + name + ": ").strip()
    products.append(name)
    prices.append(price)

# 2 & 3. Write them to products.txt in the format: ProductName | Price
with open("products.txt", "w") as file:
    for i in range(3):
        file.write(products[i] + " | " + prices[i] + "\n")

# 4. Read the file and print each line with proper formatting
print("\n----- Product List -----")
with open("products.txt", "r") as file:
    for line in file:
        print(line.strip())
