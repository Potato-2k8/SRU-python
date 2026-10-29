products = [ ("Laptop", 55000, 12),("Mouse", 499, 150),("Keyboard", 1299, 0),("Monitor", 8999, 25),("Headphones", 1999, 0),("Webcam", 2499, 40)]

print ("All products : ")

for name, price, stock in products :
    print (f"{name:<12} Rs.{price:>6} Stock:{stock}")

stocked = list(filter(lambda p : p[2] > 0 , products))
print ("\na) In-stock : ", stocked)

price = sorted(stocked, key =lambda p : p[1] , reverse = True)
print ("\nb) Ascending prices : ", price)

premium = list(map(lambda p : p[0], filter(lambda p : p[1] > 2000, stocked)))
print ("\nc) Priced above Rs.2000", premium)
