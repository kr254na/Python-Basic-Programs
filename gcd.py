num1=int(input("Enter the number 1:"))
num2=int(input("Enter the number 2:"))
gcd=1
for i in range(num1,1,-1):
    if num1%i==0 and num2%i==0:
        gcd=i
        break
print("GCD:",gcd)
