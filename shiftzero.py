l1=[]
n=int(input("Enter the number of elements:"))
for i in range(n):
    l1.append(int(input("Enter the element:")))
for i in range(1,n):
    if l1[i]==0:
        for j in range(i-1,-1,-1):
            if l1[j]==0:
                j+=1
                break
            else:
                l1[j+1]=l1[j]
        l1[j]=0
print("New List:",l1)
