n=int(input("Enter the rows:"))
for i in range(n):
    for sp in range(n-1-i):
      print(" ",end="")
    for j in range(1,i+2):
      print(j,end="")
    print("j",j,"j",end="")
    for k in range(j-1,0,-1):
      print(k,end="")
    print()
      
