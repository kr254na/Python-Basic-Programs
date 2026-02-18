import os
filename=input("Enter the filename:")
f=open(filename,"w")
for i in range(3):
    f.write(input("Enter the line:"))
    f.write("\n")
f=open(filename,"r")
print("File data:")
print(f.read())
f=open(filename,"r")
f1=open("temp.txt","w")
for i in f.read():
    if i!='\n':
        f1.write(i)
f.close()
f1.close()
os.remove(filename)
os.rename("temp.txt",filename)
f=open(filename,"r")
print("File data after editing:")
print(f.read())
