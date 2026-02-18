class Student:
    total_students=0
    def __init__(self):
        Student.total_students+=1
        self.roll=int(input("Enter the roll number:"))
        self.name=input("Enter the name:")
        self.marks={}
        self.total=0
        for i in range(3):
            sub=input("Enter the subject:")
            self.marks[sub]=int(input("Enter the marks:"))
            self.total+=self.marks[sub]
    def display(self):
        print("Roll Number:",self.roll)
        print("Name:",self.name)
        print("Marks-")
        for key,value in self.marks.items():
            print(key,':',value)
        print("Total Marks:",self.total)
        print()
stud=[]
for i in range(4):
    s=Student()
    stud.append(s)
print("Total Students:",stud[0].total_students)
print()
for i in range(4-1):
    for j in range(4-i-1):
        if stud[j].total<stud[j+1].total:
            temp1=stud[j].roll
            temp2=stud[j].name
            temp3=stud[j].marks
            temp4=stud[j].total
            stud[j].roll=stud[j+1].roll
            stud[j].name=stud[j+1].name
            stud[j].marks=stud[j+1].marks
            stud[j].total=stud[j+1].total
            stud[j+1].roll=temp1
            stud[j+1].name=temp2
            stud[j+1].marks=temp3
            stud[j+1].total=temp4
for i in range(4):
    stud[i].display()
            
