n=int(input("Enter the number of elements:"))
l1=[]
for i in range(n):
    l1.append(input("Enter the element:"))
l2=[item[i:j][-1] for item in l1 for i in range(len(item)) for j in range(i+1,len(item))]
print(l2)
lastchar=lambda iterable:[item[i:j][-1]for item in iterable for i in range(len(item))for j in range(i+1,len(item)+1)]
print(lastchar(l1))
