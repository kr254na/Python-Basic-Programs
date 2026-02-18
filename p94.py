n=int(input("Enter the number of pairs in the list:"))
l1=[]
for i in range(n):
    key=input("Enter the key:")
    value=int(input("Enter the value:"))
    l1.append((key,value))
d={}
for i in l1:
    l2=[]
    for j in l1:
        if i[0]==j[0]:
            l2.append(j[1])
    d.update({i[0]:l2})
print("Dictionary:",d)
