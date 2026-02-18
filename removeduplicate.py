l1=[]
l2=[]
len2=0
n=int(input("Enter the number of elements:"))
for i in range(n):
    l1.append(int(input("Enter the element:")))
for i in range(n):
    for j in range(len2):
        if l1[i]==l2[j]:
            break
    else:
        l2.append(l1[i])
        len2+=1
print("New List:",l2)
n=len(l2)
temp=l2[n-1]
for i in range(n-1,-1,-1):
    if i!=0:
        l2[i]=l2[i-1]
    else:
        l2[i]=temp
print("Rotated List:",l2)
