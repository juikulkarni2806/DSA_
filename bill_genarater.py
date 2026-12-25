n = int(input("Enter number of products: "))

total = 0

for i in range(n):
    name = input("Enter product name: ")
    quantity = int(input("Enter quantity: "))
    price = float(input("Enter price: "))

    amount = quantity * price
    total = total + amount

    print("\nProduct:", name)
    print("Amount:", amount)

print("\n---------- BILL ----------")
print("Total Amount:", total)

if total > 5000:
    discount = total * 10 / 100
    print("Discount:", discount)
else:
    discount = 0
    print("Discount: 0")

final_amount = total - discount

print("Final Amount:", final_amount)
print("--------------------------")