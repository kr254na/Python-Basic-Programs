filename=input("Enter the filename:")
f=open(filename,"r")
w=""
length=0
for i in f.read():
    if i==chr(32) or i=='\n':
        if length==2:
               print(w)
        w=""
        length=0
    else:
        w+=i
        length+=1
if length==2:
    print(w)
