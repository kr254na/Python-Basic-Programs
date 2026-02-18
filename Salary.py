gender=input("Enter the gender:")
experience=float(input("Enter the years of experience:"))
qualification=input("Enter the qualification:")
if gender=='Male':
    if experience>=10 and qualification=="Postgraduate":
        salary=70000
    elif experience>=10 and qualification=="Graduate":
        salary=45000
    elif experience<10 and qualification=="Postgraduate":
        salary=45000
    elif experience<10 and qualification=="Graduate":
        salary=25000
    else:
        print("Invalid")
elif gender=='Female':
    if experience>=10 and qualification=="Postgraduate":
        salary=80000
    elif experience>=10 and qualification=="Graduate":
        salary=50000
    elif experience<10 and qualification=="Postgraduate":
        salary=50000
    elif experience<10 and qualification=="Graduate":
        salary=30000
    else:
        print("Invalid")
else:
    print("Wrong choice")
print("Salary:",salary,sep="Rs")
