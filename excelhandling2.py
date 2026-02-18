import openpyxl as pxl
import xlsxwriter
from openpyxl.drawing.image import Image
wb=xlsxwriter.Workbook('data.xlsx')
ws=wb.add_worksheet()
row=7
data=['Aman','Vaibhavi']
for item in data:
    ws.write(row,1,item)
    row+=1


wb.close()

wb=pxl.load_workbook('data.xlsx')
ws=wb.active
print(ws)
ws=wb['Sheet1']
print(ws)
for col in ws['B']:
    print(col.value)

logo=Image("Krishna.jpg")
logo.height=150
logo.width=150
ws.add_image(logo,'M2')
wb.save('data.xlsx')
wb.close()

