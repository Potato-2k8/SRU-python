a = float(input("Enter first number : "))
b = float(input("Enter second number : "))

operator = input("Enter operator(+,-,*,/,%) : ")

if operator == "+":
    result = a+b
elif operator == "-":
    result = a-b
elif operator == "*":
    result = a*b
elif operator == "/":
    result = a/b
elif operator == "%":
    result = a%b
else: 
    print("Invalid operator")
    result = None

print(result)