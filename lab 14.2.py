cart = {
    "Jeans" : 2500,
    "Formal pant" : 1800,
    "Shirt" : 1200,
    "T-shirt" : 350,
    "Jacket" : 3000
}

print("Shopping Cart : ")
for product, price in cart.items():
    print(product, ":", price)

cart["Coat"] = 3500
cart["Jeans"] = 2200

cart.pop("T-shirt")

total = sum(cart.values())
print("Updated cart : ", cart)
print("Total cost : ", total)
