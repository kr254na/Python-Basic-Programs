import openpyxl as pxl
import xlsxwriter as xl
from openpyxl import Workbook,load_workbook
wb=xl.Workbook('data.xlsx')
ws=wb.add_worksheet()
ws.title='Data'
id=[1,2,3,4]
names=['Jai','Ram','Vaibavi','Krishna']
row=0
for i in id:
    ws.write(row,0,i)
    row+=1
row=0
for i in names:
    ws.write(row,1,i)
    row+=1
ws.write(4,0,'=SUM(A1:A4)')
#wb.save('data.xlsx')
wb.close()
