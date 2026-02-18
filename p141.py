import csv
f=open('employee.csv','r')
csv_reader=csv.reader(f)
next(csv_reader)
count=0
print("First Seven Records:")
for row in csv_reader:
    if count==7:
        break
    print(row)
    count+=1
names=[]
males=[]
teams=[]
highest=0
highest_employee=""
f.seek(0,0)
next(csv_reader)
for row in csv_reader:
    if row[4] not in teams:
        teams.append(row[4])
    names.append(row[0])
    if int(row[3])>highest:
        highest=int(row[3])
        highest_name=row[0]
    if row[1]=='M' or row[1]=='m':
        males.append(row[0])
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
print("Teams:",teams)
f.close()
f=open('marks.csv','w',newline="")
csv_writer=csv.writer(f)
data=[
    ['Reg_no','Name','Sub_Mark1','Sub_Mark2','Sub_Mark3'],
    ['10001','Jack','76','88','76'],
    ['10002','John','77','84','79'],
    ['10003','Alex','74','79','81']
    ]
csv_writer.writerows(data)
print("Data written")
f.close()
