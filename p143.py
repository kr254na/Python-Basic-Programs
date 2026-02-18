import csv
f=open('students.csv','r')
csv_reader=csv.reader(f)
next(csv_reader)
count=0
print("First Five Records:")
for row in csv_reader:
    if count==5:
        break
    print(row)
    count+=1
names=[]
males=[]
teams=[]
highest=0
highest_student=""
f.seek(0,0)
next(csv_reader)
for row in csv_reader:
    names.append(row[1])
    if int(row[4])>highest:
        highest=int(row[4])
        highest_name=row[1]
    if row[2]=='M' or row[2]=='m':
        males.append(row[1])
for i in range(len(names)-1):
    for j in range(len(names)-1-i):
        if names[j]>names[j+1]:
            temp=names[j]
            names[j]=names[j+1]
            names[j+1]=temp
print("Names in Alphabetical order:")
print(names)
print("Employee with highest salary:",highest_name)
print("Males:",males)
f.close()
f=open('data.csv','w',newline="")
csv_writer=csv.writer(f)
data=[
    ['Name','Age','City','Occupation','Salary'],
    ['Ram Roy','35','Mumbai','Teacher','75000'],
    ['Jack Tom','37','Delhi','Doctor','90000'],
    ['Susan Jit','33','Chennai','Engineer','85000'],
    ['Jilt Joy','40','Kolkata','Architect','70000']
    ]
csv_writer.writerows(data)
print("Data written")
f.close()
