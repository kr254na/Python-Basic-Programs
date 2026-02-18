class Student:
    def __init__(self):
        self.sname=""
        self.marks=[]
    def input(self):
        self.name=input("Enter the name of the student:")
        for i in range(1,4):
            self.marks.append(int(input(f"Enter the marks in subject {i}:")))
    def display(self):
        print(f"Name of the student : {self.name}")
        print("Marks of the subjects:")
        for i in range(1,4):
            print(f"Subject {i} : {self.marks[i-1]}")
students=[]
while True:
    ch=int(input('''Enter 1 to add student
Enter 2 to display records of all students
Enter your choice:'''))
    if ch==1:
        ob=Student()
        ob.input()
        students.append(ob)
    elif ch==2:
        for i in students:
            i.display()
    else:
        break
