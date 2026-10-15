def fibb(n):
    if n == 0:
        return 0
    elif n == 1:
        return 1
    else:
        return fibb(n-1) + fibb(n-2) 

month = int(input("Enter the no. of months you want to calculate: "))
growth = []
if month < 0:
    print("Month cannot be negative")
else :
 for i in range(month + 1):
    value = fibb(i)
    growth.append(value)

print("Plant growth pattern : ", growth) 