print("Enter the list:")
numlist=[]
idxlist=[]
for i in range(0,10):
    numlist.append(int(input("Enter the element:")))
lowest=2**31-1
for i in range(0,10):
    if numlist[i]<lowest:
        lowest=numlist[i]
for i in range(0,10):
    if numlist[i]==lowest:
        idxlist.append(i)
print("Lowest number:",lowest)
for i in range(0,10):
    if numlist[i]==lowest:
        print("Index:",i)
