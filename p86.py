n=int(input("Enter the number of elements in list:"))
l=[]
for i in range(n):
    l.append(int(input("Enter the element:")))
l=list(filter(lambda x:x<0,l))+list(filter(lambda x:x>=0,l))
print(l)
