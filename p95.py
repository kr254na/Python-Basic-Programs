n=int(input("Enter the number of subjects:"))
d={}
for i in range(n):
    sub=input("Enter the subject:")
    mm=int(input("Enter the number of marks:"))
    marks=[]
    for j in range(mm):
        marks.append(int(input("Enter the marks:")))
    d.update({sub:marks})
print(d)
upd=input("Enter the subject to update:")
mm=int(input("Enter the number of marks:"))
marks=[]
for j in range(mm):
    marks.append(int(input("Enter the marks:")))
d[upd]=marks
print(d)
