import openpyxl as pxl
from openpyxl import Workbook,load_workbook
from openpyxl.styles import Alignment,Font,PatternFill
import xlsxwriter as xl
wb=xl.Workbook('data.xlsx')#creates workbook

wb=load_workbook('data.xlsx')#loads workbook

sheet=wb['Data']
sheet.title='Data'
wb.save('data.xlsx')

#wb.add_worksheet()

ws=wb.active#active sheet
print(ws)#sheet title

sheet.sheet_properties.tabColor='ff0000'
wb.save('data.xlsx')

a=ws['A2'].value
print(a)

ws['B2'].value='Vanshika'
wb.save('data.xlsx')

ws.merge_cells('A10:C10')
wb.save('data.xlsx')

cell=ws.cell(row=7,column=2)
cell.value='Krishna'
cell.alignment=Alignment(horizontal='center',vertical='center')
ws['A7'].value=6
wb.save('data.xlsx')

ws.row_dimensions[1].height=30
ws.column_dimensions['B'].width=30
wb.save('data.xlsx')

ws.insert_cols(3)
wb.save('data.xlsx')
ws.insert_rows(2)
wb.save('data.xlsx')

ws.delete_rows(2)
ws.delete_cols(3)
wb.save('data.xlsx')

fillcolor=PatternFill(patternType='solid',fgColor='ffff00')
ws['A1'].fill=fillcolor
wb.save('data.xlsx')

cell=ws.cell(row=1,column=1)
cell.font=Font(size=15,bold=True,italic=True,name='Times New Roman')
wb.save('data.xlsx')

wb.close()
