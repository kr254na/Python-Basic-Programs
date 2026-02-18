num=int(input('Enter the number:'))
count=0
dsum=0
for i in range(2,num//2):
    if num%i==0:
        count+=1
if count==0:
    print("Prime Number")
else:
    print("Not a prime number")
copy=num;
for i in range(copy):
    if(copy==0):
        break
    dsum+=(copy%10)**3
    copy//=10 
if dsum==num:
    print("Armstrong")
else:
    print("Not armstrong")
