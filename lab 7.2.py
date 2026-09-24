marks = int(input("Enter marks of student : "))

while marks <= 0 or marks >= 100 :
    print ("Invalid marks!")
    marks = int(input("Enter marks of student : "))

if marks > 40 :
    print("The student has passed")
else :
    print("The student has failed")
