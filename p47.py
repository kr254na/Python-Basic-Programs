n=int(input("Enter the number of elements:"))
l1=[]
for i in range(n):
    l1.append(input("Enter the element:"))
l2=[ord(i) for i in l1]
print(l2)

