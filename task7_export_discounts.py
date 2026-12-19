# Name: Hasrat Shaikh
# Task 7: Mini Project - Export Discounted Prices

prices = {
    "Mouse": 500,
    "Keyboard": 800,
    "Monitor": 7000,
    "Pendrive": 400,
    "Camera": 5000
}

# Ask the user for a discount percentage
discount_input = input("Enter discount percentage: ").strip()
while not discount_input.replace(".", "", 1).isdigit() or float(discount_input) > 100:
    print("Invalid discount. Please enter a number between 0 and 100.")
    discount_input = input("Enter discount percentage: ").strip()
discount = float(discount_input)

# Write discounted prices to discount_report.txt
total_discounted = 0
with open("discount_report.txt", "w") as file:
    file.write("Product | Original Price | Discounted Price\n")
    for product in prices:
        original = prices[product]
        discounted = original - (original * discount / 100)
        total_discounted += discounted
        file.write(product + " | " + str(original) + " | " + str(discounted) + "\n")

    # Extra (optional): summary at the bottom of the file
    file.write("\nTotal Items: " + str(len(prices)) + "\n")
    file.write("Average Discounted Price: " + str(total_discounted / len(prices)) + "\n")

# After writing, read the file and print it to the terminal
print("\n----- discount_report.txt -----")
with open("discount_report.txt", "r") as file:
    print(file.read())
