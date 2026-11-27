print("SHOPPING BILL CALCULATOR")

total = 0

for i in range(1, 5):
    product = input("Enter product name: ")
    price = float(input("Enter product price: "))

    print(product, ":", price)
    total = total + price

print("\nTotal Purchase Amount: Rs.", total)