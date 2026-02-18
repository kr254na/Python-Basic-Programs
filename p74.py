def pattern(n):
    for i in range(1,n+1):
        for sp in range(i,2*n//2):
            print(" ",end="")
        for j in range(i):
            print("* ",end="")
        print("")
    for i in range(n-1,0,-1):
        for sp in range(i,2*n//2):
            print(" ",end="")
        for j in range(i):
            print("* ",end="")
        print("")
n=int(input("Enter number of rows:"))
pattern(n)
    
