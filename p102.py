import random
n1=int(input("Enter the lower limit:"))
n2=int(input("Enter the upper limit:"))
l=[]
for i in range(10):
    l.append(random.randrange(n1,n2+1))
print(l)
