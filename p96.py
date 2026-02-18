n=int(input("Enter the number of nested tuples:"))
length=int(input("Enter the length of the nested tuple:"))
t1=()
for i in range(n):
    t2=()
    for j in range(length):
        t2+=(int(input("Enter the number:")),)
    t1+=(t2,)
print(t1)
l=[]
for i in range(length):
    avg=0
    for j in t1:
        avg+=j[i]
    avg/=len(t1)
    l.append(avg)
print("Average:",l)
