num1=float(input("Enter the number 1:"))
num2=float(input("Enter the number 2:"))
num3=float(input("Enter the number 3:"))
if num1<=num2:
    if(num2<=num3):
        min=num1
        max=num3
    else:
        if num1>=num3:
            min=num3
            max=num2
        else:
            min=num1
            max=num2
else:#num1>=num2
    if(num2>=num3):
        min=num3
        max=num1
    else:#num2<=num3
        if num1>=num3:
            min=num2
            max=num1
        else:
            min=num2
            max=num3
print("Minimum Number:",min)
print("Maximum Number:",max)
