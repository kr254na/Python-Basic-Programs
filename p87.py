n=int(input("Enter the number of elements in list:"))
l=[]
for i in range(n):
    l.append(input("Enter the element:"))
def length(x):
    count=0
    for i in x:
        count+=1
    return count
l=list(filter(lambda x:length(x)==6,l))
print(l)
