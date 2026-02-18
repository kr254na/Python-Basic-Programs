d1=dict()
d2=dict()
n1=int(input("Enter number of elements in dictionary 1:"))
n2=int(input("Enter number of elements in dictionary 2:"))
print("Enter elements of dictionary 1")
for i in range(n1):
    key=input("Enter the key:")
    value=input("Enter the value:")
    d1.update({key:value})
print("Enter elements of dictionary 2")
for i in range(n2):
    key=input("Enter the key:")
    value=input("Enter the value:")
    d2.update({key:value})
l1=[]
for i,v1 in d1.items():
    for j,v2 in d2.items():
        if i==j:
            l1.append(j)
print("Overlapping Elements List:",l1)
i=0
l2=list(d1.keys())
l=len(l2)
while i<l:
    j=i+1
    while j<l:
        if l2[i] in d1 and d1.get(l2[i])==d1.get(l2[j]):
            d1.pop(l2[j])
        j+=1
    i+=1
print("Dictionary 1 after removing duplicate elements:",d1)
maxn=0
minn=2**31-5
for i,j in d1.items():
    if int(j)>int(maxn):
        maxn=j
    if int(j)<int(minn):
        minn=j
print("Minimum in dictionary 1:",minn)
print("Maximum in dictionary 1:",maxn)
    
