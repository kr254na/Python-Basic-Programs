l1=[]
l2=[]
n=int(input("Enter the number of elements:"))
for i in range(n):
    l1.append(int(input("Enter the element:")))
element=int(input("Enter the element to remove:"))
for i in range(n):
    if element!=l1[i]:
        l2.append(l1[i])
print("New List:",l2)
