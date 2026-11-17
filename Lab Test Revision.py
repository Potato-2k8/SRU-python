print("\n=======EMPLOYEE DETAILS=======")

class Employee :
    def __init__(self, ID, name, salary):
        self.ID = ID
        self.name = name
        self.salary = salary
        self.bonus = 0


    def display_details(self):
      
        self.bonus = self.salary*0.20
        
        print("Employee ID : ", self.ID)
        print("Employee Name : ", self.name)
        print("Base salary : ", self.salary)
        if self.ID.startswith ("ECE"):
            print("Department is :  ECE")
        elif self.ID.startswith ("CSE"):
            print("Department is :  CSE")
        print("Your bonus is : ", self.bonus)
        print("Your total salary is : ", self.salary + self.bonus)

e1 =Employee("CSE-0001", "M.Nihar", 70000)
e2 =Employee("CSE-0002", "M.Amaan", 53000)

print("\n")
e1.display_details()
print("\n")
e2.display_details()


    

        


