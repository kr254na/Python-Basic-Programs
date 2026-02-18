d=dict()
newd={}
n=int(input("Enter the number of subjects:"))
for i in range(n):
    key=input('Enter the name of subject:')
    value=input("Enter the marks:")
    d.update({key:value})
l1=[]
l2=[]
for key,value in d.items():
    l1.append(key)
    l2.append(value)
for i in range(len(l1)-1):
    for j in range(len(l1)-1-i):
        if l2[j]>l2[j+1]:
            l1[j],l1[j+1]=l1[j+1],l1[j]
            l2[j],l2[j+1]=l2[j+1],l2[j]
for i in range(len(l1)):
    newd.update({l1[i]:l2[i]})
print(newd)
