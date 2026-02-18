import csv
f=open('students.csv','r')
csv_reader=csv.reader(f)
data=[]
data.append(next(csv_reader))
data[0].append('Marks')
for row in csv_reader:
    print(row)
    data.append(row)
for i in range(1,len(data)):
    marks=int(input(f"Enter the marks of {data[i][1]}:"))
    data[i].append(str(marks))
print(data)
f.close()
f1=open('students.csv','w',newline="")
csv_writer=csv.writer(f1)
csv_writer.writerows(data)
f1.close()
f1=open('students.csv','r')
f2=open('students1.csv','w',newline="")
csv_writer=csv.writer(f2)
csv_reader=csv.reader(f1)
for row in csv_reader:
    csv_writer.writerow(row)
f1.close()
f2.close()
