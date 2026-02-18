l1=[]
n=int(input("Enter the number of elements:"))
length=n-1
for i in range(0,n):
    l1.append(int(input("Enter the element:")))
for i in range(0,n//2):
    a=l1[i]
    l1[i]=l1[length]
    l1[length]=a
    length-=1
print("Reversed List:",l1)
    
