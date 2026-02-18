filename=input("Enter the filename to read:")
f=open(filename,"r")
l=[]
for j in f.readlines():
    line=""
    for i in j:
        if i!='\n':
            line+=i
    l.append(line)
print(l)
