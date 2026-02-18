l1=[]
l2=[]
n1=int(input("Enter the number of elements in list 1:"))
n2=int(input("Enter the number of elements in list 2:"))
print("Enter the elements of list 1:")
for i in range(n1):
    l1.append(input("Enter the element:"))
print("Enter the elements of list 2:")
for i in range(n2):
    l2.append(input("Enter the element:"))
l3=list(filter(lambda x: x in l1,l2))
print("Intersection:",l3)
