l=[]
dup=[]
unq=[]
n=int(input("Enter the number of elements:"))
for i in range(n):
    l.append(input("Enter the element:"))
i=0
while i<len(l):
    j=i+1
    freq=1
    while j<len(l):
        if l[i]==l[j]:
            freq+=1
            l.pop(j)
            j-=1
        j+=1
    print("Frequency of",l[i],"is",freq)
    if freq==1:
        
        unq.append(l[i])
    else:
        dup.append(l[i])
    i+=1
print("Unique Elements List:",unq)
print("Duplicate Elements List:",dup)
