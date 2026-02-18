n1=int(input("Enter the number of elements:"))
n2=int(input("Enter the number of elements:"))
l1=[]
l2=[]
print("Enter the list 1:")
for i in range(n1):
    l1.append(input("Enter the element:"))
print("Enter the list 2:")
for i in range(n2):
    l2.append(input("Enter the element:"))
l3=[[i+j] for i in l1 for j in l2]
print("List:",l3)
