n=int(input("Enter the number of tuples in the list:"))
l=[]
for i in range(n):
    t=()
    length=int(input("Enter the length of tuple:"))
    for j in range(length):
        t+=(int(input("Enter the number:")),)
    l.append(t)
print(l)
i=0
while i<n:
    l1=[]
    for j in l[i]:
        l1.append(j)
    l[i]=l1
    i+=1
print(l)
