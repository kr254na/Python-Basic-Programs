l=[]
for i in range(3):
    l.append(int(input("Enter the number:")))
low=2**63-1
low2=2**63-1
low3=2**63-1
for i in l:
    if low>i:
        low3=low2
        low2=low
        low=i
    elif low2>i:
        low3=low2
        low2=i
    elif low3>i:
        low3=i
print("Lowest:",low)
print("Second Lowest:",low2)
print("Third lowest:",low3)
