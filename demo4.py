f=open('file1.txt')
f1=open('file2.txt','w')
spacefound=False
for i in f.read():
    if i=='\n':
        f1.write(i)
        spacefound=True
    elif (i==' ') and spacefound==False:
        spacefound=True
        f1.write(i)
    elif (i==' ') and spacefound==True:
        pass
    else:
        f1.write(i)
        spacefound=False
f1.close()
