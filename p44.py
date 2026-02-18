d1=dict()
d2=dict()
d3=dict()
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
print("Overlapping Elements List",l1)
for i,v1 in d1.items():
    counter=0
    for j,v2 in d1.items():
        if v1==v2:
            counter+=1
    if counter==1:
        d3.update({i:v1})
print("After removing Duplicate elements:",d3)
maxn=0
minn=2**31-5
for i,j in d3.items():
    if int(j)>int(maxn):
        maxn=j
    if int(j)<int(minn):
        minn=j
print("Minimum:",minn)
print("Maximum:",maxn)
    
        
    
