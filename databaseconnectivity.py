import mysql.connector as msql
try:
    mydb=msql.connect(host="localhost",user="root",password="krishna2004@",)
    if mydb.is_connected()==False:
        print("Not connected")
    else:
        print(mydb)
except(e):
    print(e)
