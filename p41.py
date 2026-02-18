d1={}
l1=[]
for i in range(int(input("Enter number of elements:"))):
    print("Enter name of student",i+1,end=':')
    d1.update({input():'none'})
for i in d1:
    for j in range(3):
        print("Enter the marks of subject",j+1,"of",i)
        l1.append(int(input()))
    d1[i]=l1
    l1=[]
print(d1)
highesttotal=0
topper=""
for key,value in d1.items():
    total=0
    for val in value:
        total+=val
    if total>highesttotal:
        highesttotal=total
        topper=key
print("Highest Scorer:",topper)
