l=[]
for i in range(10):
    l.append(int(input("Enter the number:")))
low=2**63-1
low2=2**63-1
for i in l:
    if low>i:
        low2=low
        low=i
    elif low2>i:
        low2=i
print("Lowest:",low)
print("Second Lowest:",low2)
