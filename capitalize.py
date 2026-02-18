statement=input("Enter the string:")
newstr=""
if(ord(statement[0])<=122 and ord(statement[0])>=97):
    newstr+=chr(ord(statement[0])-32)
for i in range(1,len(statement)):
    if statement[i]==' ' and ord(statement[i+1])>=97 and ord(statement[i+1])<=122:
        newstr+=' '+chr(ord(statement[i+1])-32)
    else:
        if statement[i-1]!=' ':
            newstr+=statement[i]
print("Statement:",newstr)
