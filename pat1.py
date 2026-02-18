n=int(input("Enter the number of rows:"))
space=2*n-1
for i in range(1,n+1):
    for sp in range(0,space):
        print(" ",end="")
    space-=2
    for j in range(1,i+1):
        print(j,end=" ")
    for k in range(i-1,0,-1):
        print(k,end=" ")
    print("")
