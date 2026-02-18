string=input("Enter the string:")
isNumber=lambda s:s.replace('.','',1).isdigit()
if(isNumber(string)):
    print("It is a number")
else:
    print("It is not a number")
