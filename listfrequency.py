l=[]
n=int(input("Enter the number of elements:"))
for i in range(n):
    l.append(input("Enter the element:"))
freqlist=[]
for i in range(0,256):
    count=0
    for j in range(n):
        if l[j]==chr(i):
            count=count+1
    freqlist.append(count)
    if count!=0:
        print("Frequency of",chr(i),":",count)
print("Unique Characters:-")
for i in range(0,256):
    if freqlist[i]==1:
        print(chr(i))
print("Duplicate characters:-")
for i in range(0,256):
    if freqlist[i]!=1 and freqlist[i]!=0:
        print(chr(i))
