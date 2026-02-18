n=int(input("Enter the number of elements:"))
l1=[]
for i in range(n):
    l1.append(int(input("Enter the element:")))
l2=[x**3 if x%2!=0 else x**2 for x in l1]
print(l2)
