income=int(input("Enter the taxable income:"))
if income<150000:
    tax=0
elif income>=150001 and income<=300000:
    tax=10/100*income
elif income>300000 and income<=500000:
    tax=20/100*income
else:
    tax=30/100*income
print("Tax:",tax,sep="Rs")
