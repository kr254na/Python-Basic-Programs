import random
n=int(input("Enter the number of digits:"))
power=0
num=0
if n==1:
    num+=random.randrange(0,10)
else:
    for i in range(n-1):
        num+=random.randrange(0,10)*pow(10,power)
        power+=1
    num+=random.randrange(1,10)*pow(10,power)
print(num)
