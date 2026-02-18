l1=[]
n=int(input("Enter the number of elements:"))
for i in range(n):
    l1.append(int(input("Enter the element:")))
temp=l1[n-1]
for i in range(n-1,-1,-1):
    if i!=0:
        l1[i]=l1[i-1]
    else:
        l1[i]=temp
print("Rotated List:",l1)
