import time

correct_pin = "6767"
attempts = 0

while attempts < 4:
    pin = input("Enter PIN : ")

    if pin == correct_pin:
        print("Access granted")
        break

    attempts += 1 

    if attempts == 4:
     print("Card Blocked")