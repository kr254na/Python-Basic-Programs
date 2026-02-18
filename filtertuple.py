t1=()
t2=()
n=int(input("Enter the number of pairs:"))
for i in range(n):
    n1=int(input("Enter the element 1:"))
    n2=int(input("Enter the element 2:"))
    t1+=((n1,n2),)
print("Tuple:",t1)
for i in range(n):
    if t1[i][0]<t1[i][1]:
        t2+=(t1[i],);
print("Filtered tuple:",t2)
t3=tuple(filter(lambda x:x[1]>x[0],t1))
print("Filtered tuple using lambda:",t3)
