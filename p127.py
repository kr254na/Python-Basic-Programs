class Employee:
    total_employees=0
    def __init__(self):
        Employee.total_employees+=1
        self.name=""
        self.designation=""
        self.salary=0
    def input(self):
        self.name=input("Enter the name:")
        self.designation=input("Enter the designation of employee:")
        self.salary=int(input("Enter the salary of employee:"))
    def display(self):
        print("Name:",self.name)
        print("Designation:",self.designation)
        print("Salary:",self.salary)
        print()
emp=[]
while True:
    ch=int(input('''Enter 1 to add new employee
Enter 2 to display records of all employees
Enter 3 to check total number of employees
Enter your choice:'''))
    if ch==1:
        e=Employee()
        e.input()
        emp.append(e)
        print()
    elif ch==2:
        for i in range(len(emp)):
            emp[i].display()
        print()
    elif ch==3:
        try:
            print("Total Employees:",emp[0].total_employees)
        except:
            print("No Employees")
        print()
    else:
        break
            
