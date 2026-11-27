
print("===== SHOPPING BILL CALCULATOR =====")

# Accept product names and prices
product1 = input("Enter first product name: ")
price1 = float(input("Enter first product price: "))

product2 = input("Enter second product name: ")
price2 = float(input("Enter second product price: "))

product3 = input("Enter third product name: ")
price3 = float(input("Enter third product price: "))

product4 = input("Enter fourth product name: ")
price4 = float(input("Enter fourth product price: "))

# Additional product
product5 = "Bluetooth Speaker"
price5 = float(input("Enter Bluetooth Speaker price: "))

# Calculate total amount
total = price1 + price2 + price3 + price4 + price5

# Display bill
print("\n===== PURCHASE DETAILS =====")
print(product1, ":", price1)
print(product2, ":", price2)
print(product3, ":", price3)
print(product4, ":", price4)
print(product5, ":", price5)

print("-----------------------------")
print("Total Purchase Amount: Rs.", total)
