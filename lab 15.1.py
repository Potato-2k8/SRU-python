with open ("student.txt" , "w") as file:
  for i in range(5):
      print(f"\nEnter details for student {i+1} :")
      name = input("Enter Name : ")
      roll = input("Enter Roll number : ")
      marks = float(input("Enter Marks : "))
      file.write(f"{name}, {roll}, {marks}\n")
      
print("\nStudent records successfully entered")

total = 0
count = 0

with open("student.txt" , "r") as file:
    for line in file :
        
        name, roll, marks = line.strip().split(",")
        
        marks = float(marks)
        
        print(name, roll, marks)
        
        count = count + 1
        total = total / count
 
if count > 0:
    avg = total / count
    print("\nAverage marks : ", avg)
    
print("\nEnter New student details : ")

name = input("Enter Name : ")
roll = input("Enter Roll number : ")
marks = float(input("Enter Marks : "))   

with open("student.txt", "a") as file:
    file.write(f"{name}, {roll}, {marks}\n")