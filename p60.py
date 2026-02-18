sid=int(input("Enter the ID:"))
name=input("Enter the name:")
marks=[]
for i in range(5):
    marks.append(int(input("Enter the marks of subject:")))
ch=input("Enter 1 to input grandtotal and 2 to continue:")
if ch==1:
    grandtotal=int(input("Enter the gradtotal:"))
def percent(marks,grandtotal=500):
    total=0
    for i in marks:
        total+=i
    return total/grandtotal*100
print("ID:",sid)
print("Name:",name)
if ch==1:
    print("Percentage:",percent(marks,grandtotal),"%")
else:
    print("Percentage:",percent(marks),"%")
