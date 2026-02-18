l1=[]
n=int(input("Enter the number of elements:"))
for i in range(0,n):
    l1.append(int(input("Enter the element:")))
for i in range(0,n):
    if i%2==0:
        l1[i]=l1[i]**2
    else:
        l1[i]=l1[i]**3
print("New List:",l1)
