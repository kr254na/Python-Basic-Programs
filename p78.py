n1=int(input("Enter the number of elements in list 1:"))
n2=int(input("Enter the number of elements in list 2:"))
l1=[]
l2=[]
for i in range(n1):
    l1.append(int(input("Enter the element:")))
for i in range(n2):
    l2.append(int(input("Enter the element:"))) 
func=lambda x,y:list(map(lambda l1,l2:l1+l2,l1,l2))
s=func(l1,l2)
print(s)
