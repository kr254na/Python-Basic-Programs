l1=[]
for i in range(5):
    l1.append(int(input()))
for i in range(0,4):
    if l1[i]==0:
        for j in range(i,4):
            l1[j]=l1[j+1]
        l1[4]=0
        if l1[i]==0:
            i=i-1
print(l1)
                
        
        
