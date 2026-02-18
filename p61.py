def pattern(n):
    for i in range(1,n+1):
        for sp in range(i,2*n//2):
            print(" ",end="")
        for j in range(i):
            print("# ",end="")
        print("")
    for i in range(n-1,0,-1):
        for sp in range(i,2*n//2):
            print(" ",end="")
        for j in range(i):
            print("# ",end="")
        print("")
def magic(num):
    n=num
    s=0
    while n>9:
        s=0
        while n!=0:
            d=n%10
            n//=10
            s+=d
        n=s
    if num==1:
        print("Magic Number")
    elif s==1:
        print("Magic number")
    else:
        print("Not a Magic Number")
ch=int(input("Enter 1 for pattern and 2 for magic number:"))
if ch==1:
    n=int(input("Enter number of rows:"))
    pattern(n)
else:
    num=int(input("Enter number:"))
    magic(num)



