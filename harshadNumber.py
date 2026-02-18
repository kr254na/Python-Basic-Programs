n=int(input("Enter the number:"))
copy=n
s=0
while copy!=0:
    d=copy%10
    copy//=10
    s+=d
if n%s==0:
    print("Niven or Harshad Number")
else:
    print("Not a Niven Number")
