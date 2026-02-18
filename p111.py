filename=input("Enter the filename:")
word=input("Enter the word:")
freq=0
f=open(filename,"r")
w=""
for i in f.read():
    if i==chr(32) or i=='\n':
        if word==w:
               freq+=1
        w=""
    else:
        w+=i
if word==w:
    freq+=1
print(f"Frequency of {word}={freq}")
