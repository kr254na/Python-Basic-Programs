statement=input("Enter the statement:")
length=0
newst=""
for i in statement:
    length+=1
for i in range(length):
    if (statement[i]=='A' or statement[i]=='E' or statement[i]=='I' or statement[i]=='O'or statement[i]=='U'
        or statement[i]=='a' or statement[i]=='e' or statement[i]=='i' or statement[i]=='o' or statement[i]=='u'):
        newst+=chr(ord(statement[i])+1)
    else:
        newst+=statement[i]
print("New statement:",newst)
    
    
