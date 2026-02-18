filename=input("Enter the filename:")
first=input("Enter the first character:")
last=input("Enter the last character:")
f=open(filename,"r")
def printword(f):
    w=""
    length=0
    for i in f.read():
        if i==chr(32) or i=='\n':
            if w:
                if w[0]==first and w[length-1]==last:
                       print(w)
            w=""
            length=0
        else:
            w+=i
            length+=1
    if w[0]==first and w[length-1]==last:
        print(w)
printword(f)
