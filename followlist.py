l1=[]
l2=[]
l3=[]
n1=int(input("Enter the number of elements in list 1:"))
n2=int(input("Enter the number of elements in list 2:"))
print("Enter the list 1")
for i in range(n1):
    l1.append(int(input("Enter the element:")))
print("Enter the list 2")
for i in range(n2):
    l2.append(int(input("Enter the element:")))
for i in l1:
    l3.append(i)
    for j in l2:
        l3.append(j)
print("New List:",l3)
