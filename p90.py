s=input("Enter the string:")
d={}
for i in s:
    count=0
    for j in s:
        if j==i:
            count+=1
    d[i]=count
print(d)