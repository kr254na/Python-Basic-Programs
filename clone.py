l1=[]
print(id(l1))
n=int(input("Enter the number of elements:"))
for i in range(n):
    l1.append(int(input("Enter the element:")))
l2=l1[:]
del l1[:]
for i in (l2):
    for j in l2:
        if i not in l1:
            l1.append(i)
print(l1)
print(id(l1))
