n=int(input("Enter the number:"))
factor=0
for i in range(2,n//2):
    if n%i==0:
        factor+=1
if factor==0:
    print("Prime number")
else:
    print("Not a Prime Number")
