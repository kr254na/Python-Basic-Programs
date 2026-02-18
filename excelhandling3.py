import openpyxl
from openpyxl import Workbook,load_workbook
wb=load_workbook('data.xlsx')
ws=wb.active
ws['A6']='=SUM(A1:A5)'
wb.save('data.xlsx')
wb.close()
