print("=======CALCULATOR=======")
print("1.Addition")
print("2.Subtraction")

choice = input("Enter your choice : ")

if choice == "1":
    a = float(input("Enter first number : "))
    b = float(input("Enter second number : "))
    print("Addition = ", a+b)

elif choice == "2":
    a = float(input("Enter first number : "))
    b = float(input("Enter second number : "))
    print("Subtraction = ", a-b)

else:
    print("Invalid choice")
    