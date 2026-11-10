students = {
    101 : {"Name" : "Rahul" , "Marks" : 76 },
    102 : {"Name" : "Priya" , "Marks" : 67 },
    103: {"Name" : "Rohan" , "Marks" : 30 },
}

print ("Student database : ")
for roll, details in students.items():
    print(roll, details)
    
search = int(input("Enter the roll no : "))
    
if search in students :
    print("\nStudent found")
    print(students[search])
else:
    print("\nStudent not found")
    
students[101]["Marks"] = 48

print("\nStudents with marks higher than 40 : ")
for roll, details in students.items():
    if details["Marks"] > 40 :
        print(roll, details["Name"] , details["Marks"]) 