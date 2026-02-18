s1=input("Enter the string 1:")
s2=input("Enter the string 2:")
if len(s1)>1 and len(s2)>1:
    s3=s2[0]+s2[1]
    for i in range(2,len(s1)):
        s3+=s1[i]
    s3+=" "
    s3+=s1[0]+s1[1]
    for i in range(2,len(s2)):
        s3+=s2[i]
    print(s3)
else:
    print("Invalid")
