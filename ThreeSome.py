num1=float(input("Enter the number 1:"))
num2=float(input("Enter the number 2:"))
num3=float(input("Enter the number 3:"))
sum1=num1+num2+num3
if num1!=num2 and num2!=num3 and num1!=num3:
    sum2=num1+num2+num3
elif num1==num2 and num3==num2:
    sum2=0
elif num1==num2:
    sum2=num3
elif num1==num3:
    sum2=num2
else:
    sum2=num1
print("Sum of all numbers:",sum1)
print("Sum of non duplicate numbers:",sum2)
