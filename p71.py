m=int(input("Enter the value of m:"))
n=int(input("Enter the limit:"))
for i in range(2,n):
    if i%m==0:
        print(i,end="")
        if i%2==0:
            print("- Even")
        else:
            print("- Odd")
