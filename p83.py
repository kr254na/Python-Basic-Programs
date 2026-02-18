n=int(input("Enter the number of tuples in list:"))
l=[]
for i in range(n):
    t=()
    t+=(input("Enter the ID of student:"),)
    t+=(input("Enter the Name of student:"),)
    t+=(input("Enter the Total Marks of student:"),)
    l.append(t)
def bubblesort(l,key=lambda x:x[0]):
    for i in range(len(l)):
        for j in range(len(l)-1-i):
            if key(l[j])>key(l[j+1]):
                l[j],l[j+1]=l[j+1],l[j]
    return l
newlist=bubblesort(l)
print(newlist)
    
