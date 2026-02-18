d=dict()
k=11
l=20
for i in range(120,123):
    l1=[]
    for j in range(k,l):
        l1.append(j)
    d.update({chr(i):l1})
    k+=10
    l+=10
for key,value in d.items():
    print(key,"has value",value)
print("Fifth values:")
for key,value in d.items():
    print(key,":",value[4])
