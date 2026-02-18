t1=tuple()
t2=tuple()
t3=tuple()
n1=int(input("Enter the number of elements in tuple 1:"))
n2=int(input("Enter the number of elements in tuple 2:"))
print("Enter the tuple 1")
for i in range(n1):
    t1+=((int(input("Enter the element:"))),)
print("Enter the tuple 2")
for i in range(n2):
    t2+=((int(input("Enter the element:"))),)
for i in range(n1):
    t3+=(t1[i],)
    for j in t2:
        t3+=(j,)
print("New Tuple:",t3)
