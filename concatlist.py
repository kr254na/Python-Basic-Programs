l1=[]
l2=[]
l3=[]
length1=int(input("Enter the number of elements in list 1:"))
length2=int(input("Enter the number of elements in list 2:"))
print("Enter the elements of the list 1")
for i in range(0,length1):
    l1.append(int(input("Enter the element:")))
print("Enter the elements of the list 2")
for i in range(0,length2):
    l2.append(int(input("Enter the element:")))
if length2>length1:
    biglength=length2
else:
    biglength=length1
for i in range(0,biglength):
    if i<length1:
        l3.append(l1[i])
    if i<length2:
        l3.append(l2[i])
print("Concatenated List:",l3)
