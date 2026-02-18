amt=int(input("Enter the amount:"))
code=input("Enter the code:")
codelist=['sh','pt','sht']
if (amt>0 and amt<=100):
    if code==codelist[0]:
        dis=0
    elif code==codelist[1]:
        dis=3/100*amt
    elif code==codelist[2]:
        dis=5/100*amt
    else:
        print("Invalid")
elif (amt>100 and amt<=200):
    if code==codelist[0]:
        dis=5/100*amt
    elif code==codelist[1]:
        dis=8/100*amt
    elif code==codelist[2]:
        dis=10/100*amt
    else:
        print("Invalid")
elif (amt>200 and amt<=300):
    if code==codelist[0]:
        dis=10/100*amt
    elif code==codelist[1]:
        dis=12/100*amt
    elif code==codelist[2]:
        dis=15/100*amt
    else:
        print("Invalid")
elif amt>300:
    if code==codelist[0]:
        dis=18/100*amt
    elif code==codelist[1]:
        dis=20/100*amt
    elif code==codelist[2]:
        dis=22/100*amt
    else:
        print("Invalid")
else:
    print("Invalid")
print("Discount:Rs",dis)
