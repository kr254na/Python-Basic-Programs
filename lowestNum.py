print("Enter the list:")
numlist=[]
flag=0
for i in range(0,10):
    numlist.append(int(input("Enter the element:")))
lowest=2**31-1
for i in range(0,10):
    if numlist[i]<lowest:
        lowest=numlist[i]
print("Lowest number:",lowest)
secondlowest=2**31 -1
for i in range(0,10):
    if numlist[i]<secondlowest and numlist[i]>lowest:
        secondlowest=numlist[i]
        flag=1
if flag==1:
    print("Second lowest:",secondlowest)
else:
    print("All numbers are equal")
