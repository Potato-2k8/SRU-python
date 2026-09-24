name = input("Enter student name : ")
roll = input("Enter roll number : ")
CGPA = float(input("Enter CGPA : "))

print("\n------Student report card------")
print(f"Name =  {name}")
print(f"Roll number = {roll}")
print(f"C.G.P.A = {CGPA}")
if CGPA == 10:
    print ("\nCongrats! You topped the semester!!!")
elif CGPA >= 9 and CGPA < 10:
    print ("\nCongrats! Your performance was excellent!!")
elif CGPA >= 7.5  and CGPA < 9:
    print ("\nCongrats! Your performance was exceptional!")
elif CGPA >= 4 and CGPA < 7.5:
    print ("\nCongrats, you passed! Try to do better next time.")
elif CGPA >= 0 and CGPA <4:
    print ("\nFail! Please contact the exam branch for re-evaluation or re-exam")
else:
    print ("\nInvalid C.G.P.A")
