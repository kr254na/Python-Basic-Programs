def decToBin(n):
    binary=0
    p=0
    while n>=1:
        binary+=(n%2*pow(10,p))
        p+=1
        n=n//2
    return binary
def binToDec(n):
    decimal=0
    p=0
    while n!=0:
        decimal+=(n%10*pow(2,p))
        n=n//10
        p+=1
    return decimal
ch=int(input("Enter 1 for decimal to binary\nEnter 2 for binary to decimal \n"))
if ch==1:
    n=int(input("Enter the number:"))
    print("Binary:",decToBin(n))
else:
    n=int(input("Enter the number:"))
    print("Decimal:",binToDec(n))
