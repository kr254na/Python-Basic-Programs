d1={}
d2={}
n=int(input("Enter number of items in dictionary:"))
for i in range(n):
    d1.update({input("Enter the name:"):int(input("Enter the marks:"))})
limit1=int(input("Enter the minimum limit of marks or -1 for no limit:"))
limit2=int(input("Enter the maximum limit of marks or -1 for no limit:"))
for key,value in d1.items():
    if limit2>=value>=limit1 and limit1>-1 and limit2>-1:
        d2.update({key:value})
    elif limit2>=value and limit1==-1:
        d2.update({key:value})
    elif limit1>=-1 and limit1<=value and limit2==-1:
        d2.update({key:value})
    elif limit1==-1 and limit2==-1:
        d2.update({key:value})
    else:
        pass
print("Filtered dictionary:",d2)
