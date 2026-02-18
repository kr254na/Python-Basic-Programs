num=int(input('Enter the number:'))
type=input("Enter the type of number:")
if type=="decimal":
    increment=1
    binary=0
    for i in range(num):
        if num==0 or num==1:
            binary=increment*num+binary
            break
        d=num%2
        binary=increment*d+binary
        num=num//2
        increment*=10
    print("Binary equivalent:",binary)
elif type=='binary':
    increment=0
    decimal=0
    for i in range(num):
        if num==0:
            break;
        d=num%10
        decimal=decimal+d*(2**increment)
        num=num//10
        increment+=1
    print("Decimal equivalent:",decimal)
else:
    print("Invalid")
        
