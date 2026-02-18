d1={}
d2={}
l1=()
for i in range(int(input("Enter number of elements:"))):
    print("Enter name of student",i+1,end=':')
    d1.update({input():'none'})
for i in d1:
    for j in range(3):
        print("Enter the marks of subject",j+1,"of",i)
        l1+=(int(input()),)
    d1[i]=l1
    l1=()
print("Original dictionary:",d1)
for key,value in d1.items():
    d2.update({value:key})
print("Reverse mapping:",d2)

