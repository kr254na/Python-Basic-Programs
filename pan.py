 username=input("Enter the username:")
pan=input("Enter the pan number:")
count=0
for i in pan:
    count+=1
    if count<=5 or count==10:
        if ord(i)<65 or ord(i)>90:
          print("Invalid pan number")
          break;
        
else:
    if count==10:
        print("Pan number is valid")
    else:
        print("Pan number is not valid")
