n=int(input("Enter the limit:"))
l=list(filter(lambda x:x%2==0 and x%4==0,range(1,n+1)))
print(l)
