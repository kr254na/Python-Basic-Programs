num1=float(input("Enter the number:"))
num2=float(input("Enter the number:"))
num3=float(input("Enter the number:"))
if num1<=num2:
    if num2<=num3:
        print("Ascending Order:")
        print(num1,num2,num3,sep=',')
    elif num2>=num3 and num3>=num1:
        print("Ascending Order:")
        print(num1,num3,num2,sep=',')
    else:
        print("Ascending Order:")
        print(num3,num1,num2,sep=',')
elif num1>=num2:
     if num2>=num3:
        print("Ascending Order:")
        print(num3,num2,num1,sep=',')
     elif num2<=num3 and num3<=num1:
        print("Ascending Order:")
        print(num2,num3,num1,sep=',')
     else:
        print("Ascending Order:")
        print(num2,num1,num3,sep=',')
