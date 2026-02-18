s=input("Enter the string:")
s1=""
if len(s)<2:
    print("Empty String")
else:
    for i in range(0,2):
        s1+=s[i]
    for i in range(len(s)-2,len(s)):
        s1+=s[i]
    print(s1)
