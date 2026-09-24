bill_number = int(input("Enter bill number: "))

digit_sum = 0

while bill_number > 0:
    digit = bill_number%10
    digit_sum += digit
    bill_number //= 10

print("Sum of digits =", digit_sum)
