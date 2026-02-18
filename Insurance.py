gender = input("Enter the gender:")
status= input("Enter the marital status:")
age=int(input("Enter the age:"))
if status=='M':
    print("Insured")
else:
        if gender=='M' and age>30:
           print("Insured")
        elif gender=='F' and age>25:
            print("Insured")
        else:
            print("Not Insured")
