n=int(input("Enter number of elements:"))
l=[]
for i in range(n):
    l.append(int(input("Enter the element:")))
print("Palindrome Numbers:")
for i in l:
    copy=i
    rev=0
    while copy!=0:
        d=copy%10
        copy//=10
        rev=rev*10+d
    if rev==i:
        print(i)
