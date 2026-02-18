from openpyxl import load_workbook
from openpyxl.chart import LineChart,Reference
wb=load_workbook('data.xlsx')
ws=wb.active
chart=LineChart()
data=Reference(ws,min_col=3,min_row=1,max_row=8,max_col=5)
chart.title='Test Marks'
chart.y_axis.title='Marks'
chart.x_axis.title='Student'
x_values=Reference(ws,range_string='ws!A2:A7')
chart.add_data(data,titles_from_data=True)
chart.set_categories(x_values)
ws.add_chart(chart,'F5')
wb.save('data.xlsx')
