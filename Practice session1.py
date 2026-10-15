total = 0
items = 0

while items <5:
    price = int(input("Give price of items: "))
    items = items+1
    total = total+price

print("Total bill : " , total)