import openpyxl as pxl
from openpyxl.styles import Alignment,Font,PatternFill
from openpyxl.chart import LineChart,Reference
wb=pxl.load_workbook('data.xlsx')
ws=wb.active
for col in ws['A']:
    print(col.value)
for row in ws[1]:
    print(row.value)
print(ws['A5'].value)
ws.sheet_properties.tabColor='ffffff'
ws.merge_cells('A10:A12')
cell=ws.cell(row=10,column=2)
cell.value=99
cell.alignment=Alignment(horizontal='center')
cell.font=Font(italic=True,size=13)
ws.insert_rows(1)
ws.insert_cols(1)
ws.delete_cols(1)
ws.delete_rows(1)
ws.row_dimensions[1].height=30
wb.save('data.xlsx')
chart=LineChart()
data=Reference(ws,min_col=1,max_col=2,min_row=2,max_row=5)
chart.tile='chart'
chart.y_title='y'
chart.x_title='x'
chart.add_data(data,titles_from_data=False)
ws.add_chart(chart,'F10')
wb.save('data.xlsx')
