import math
n=int(input())
n2=int(input())
def dectobin(n):
    bina=0
    p=0
    while n!=1:
        d=n%2
        n//=2
        bina=bina+d*(10**p)
        p+=1
    bina+=1*10**p
    return bina
def bintodec(n):
    dec=0
    p=0
    while n!=0:
        dec+=n%10*(int)(math.pow(2,p))
        n//=10
        p+=1
    return dec
print(dectobin(n))
print(bintodec(n2))
