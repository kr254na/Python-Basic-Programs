n=int(input("Enter the number of elements:"))
l=[]
for i in range(n):
    l.append(int(input("Enter the number:")))
l=list(filter(lambda x:x>0,l))
print(l)
