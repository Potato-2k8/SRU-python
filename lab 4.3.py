n = int(input("Enter number of stundents: "))

present = 0
absent = 0

for i in range(1, n+1):

    status = int(input(f"Student {i} (1 = present, 0 = absent):"))

    if status == 1:
      present += 1
    else:
     absent += 1

print("Present Students = ", present)
print("Absent Students = ", absent)