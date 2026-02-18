tup=tuple()
st=int(input("Enter the number of students:"))

for i in range(st):
    m1=int(input("Enter the marks of subject 1:"))
    m2=int(input("Enter the marks of subject 2:"))
    m3=int(input("Enter the marks of subject 3:"))
    tup+=((m1,m2,m3),)
print("Tuple:",tup)
for i in range(st):
    total=0
    for j in range(3):
        total+=tup[i][j]
        avg=total/3
    print("Total of student ",i+1,":",total)
    print("Average of student ",i+1,":",(avg))
