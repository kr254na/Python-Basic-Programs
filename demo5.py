import openpyxl as pxl
from openpyxl import load_workbook,workbook
import xlsxwriter as xl
wb=xl.Workbook('data.xlsx')
ws=wb.add_worksheet()
ws.write(0,0,'ID')
ws.write(0,1,'Name')
ws.write(0,2,'Marks')
row=1
sid=[1,2,3]
names=['Jai','Ram','Ajay']
marks=[23,46,74]
for i in sid:
    ws.write(row,0,i)
    row+=1
row=1
for i in names:
    ws.write(row,1,i)
    row+=1
row=1
for i in marks:
    ws.write(row,2,i)
    row+=1
wb.close()
wb=load_workbook('data.xlsx')
ws=wb.active
for col in ws['B']:
    print(col.value)
