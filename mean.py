tup=tuple()
count=0
mean=0
tup=eval(input("Enter the tuple:"))
for i in range(len(tup)):
    count+=1
    mean+=tup[i]
mean/=count
print("Mean:",mean)
