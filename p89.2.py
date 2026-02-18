n=int(input("Enter the number of elements:"))
l1=[]
for i in range(n):
    l1.append(input("Enter the string:"))
def anagram(s1,s2):
    if sorted(s1,key=lambda x:x)==sorted(s2,key=lambda x:x):
        return True
    else:
        return False
l2=[]
l2=list(filter(lambda x:anagram(l1[0],x),l1))
print(l2)
