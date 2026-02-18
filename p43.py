d1=dict()
for i in range(12):
    print("Enter name of month",i+1,end=':')
    d1.update({input():'none'})
for i in d1:
    print("Enter the days in",i,":")
    d1[i]=int(input())
l1=[]
for key in d1:
    l1.append(key)
for i in range(len(l1)-1):
    for j in range(len(l1)-1-i):
        if l1[j]>l1[j+1]:
            temp=l1[j]
            l1[j]=l1[j+1]
            l1[j+1]=temp
print(l1)
print("Months of 31 days each")
for i,j in d1.items():
    if j==31:
        print(i)
            
