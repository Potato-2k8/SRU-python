students = {
    "Naman" : 40,
    "Sathwik" : 60,
    "Amaan" : 70,
    "Nihar" : 65,
    "Harsha" : 90
}
print("Student marks")
for name, marks in students.items():
    print (name, ":", marks)
    
students["Siri"] = 85
students["Sahithi"] = 50
students["Amrutha"] = 80
students["Chaitra"] = 35

toffer = max(students, key = students.get)

print("\nUpdated Dictionary : ", students)
print(" \nTopper : ", toffer)
print("\nHighest marks : ", students[toffer])