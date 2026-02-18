class Student:
    total_students=0
    def __init__(self):
        Student.total_students+=1
        self.roll=int(input("Enter the roll number:"))
        self.name=input("Enter the name:")
        self.marks={}
        for i in range(3):
            sub=input("Enter the subject:")
            self.marks[sub]=int(input("Enter the marks:"))
    def display(self):
        print("Roll Number:",self.roll)
        print("Name:",self.name)
        tot=0
        print("Marks-")
        for key,value in self.marks.items():
            print(key,':',value)
            tot+=value
        print(f"Total Marks:{tot}")
        print()
stud=[]
while True:
    ch=int(input('''Enter 1 to add student
Enter 2 to display the information of all students
Enter your choice:'''))
    if ch==1:
        s=Student()
        stud.append(s)
    elif ch==2:
        for i in stud:
            i.display()
    else:
        break
        
            
