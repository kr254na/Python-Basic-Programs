from functools import reduce
n=int(input("Enter the number of tuples in the list:"))
l=[]
for i in range(n):
    t=()
    length=int(input("Enter the length of tuple"))
    for j in range(length):
        t+=(int(input("Enter the number:")),)
    l.append(t)
print(l)
for i in range(len(l)):
    l[i]=reduce(lambda x,y:x+y,l[i])
print(l)
