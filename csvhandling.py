import csv
f=open('data.csv')
csv_reader=csv.reader(f)
next(csv_reader)
for i in csv_reader:
    print(i)
'''f=open('data.csv','a',newline="")
csv_writer=csv.writer(f)
data=[['Krishna','20','Lucknow','Engineer','65000'],
      ['Jai','25','Kolkata','Businessman','56000']]
csv_writer.writerows(data)
f.close()'''
f=open('data.csv','a+',newline="")
f.seek(0,0)
l=[]
csv_reader=csv.reader(f)
header=next(csv_reader)
for i in csv_reader:
    l.append(i)
header.append('Position')
f=open('data.csv','w',newline="")
csv_writer=csv.writer(f)
csv_writer.writerow(header)
for i in l:
    i.append(input(f"Enter the position of {i[0]}:"))
    csv_writer.writerow(i)
f.close()
