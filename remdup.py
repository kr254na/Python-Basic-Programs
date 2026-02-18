l=[1,1,1,1,1,1]
n=0
while n!=len(l):
    i=n+1
    while i<len(l):
        if l[n]==l[i]:
            l.pop(i)
            i-=1
        i+=1
    n+=1
print(l)
        
