n = int(input("Enter number of items: "))

total_bill= 0

for i in range(1, n+1):
    price = float(input(f"Enter price of item {i}: "))
    total_bill += price

print("Total Bill Amount = Rs.", total_bill)