n=int(input("Enter the number of lists in list:"))
l=[]
for i in range(n):
    l.append(eval(input("Enter the list:")))
def maxlen(l):
    maxl=0
    for i in range(len(l)):
        length=0
        for j in l[i]:
            length+=1
        if length>maxl:
            maxl=length
    return maxl
def minlen(l):
    minl=2**63-1
    for i in range(len(l)):
        length=0
        for j in l[i]:
            length+=1
        if length<minl:
            minl=length
    return minl
maxlist=list(filter(lambda x:len(x)==maxlen(l),l))
minlist=list(filter(lambda x:len(x)==minlen(l),l))
print("Maximum length:",maxlist)
print("Minimum length:",minlist)
