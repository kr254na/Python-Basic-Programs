from datetime import datetime
class Person:
    def __init__(self,name,dob):
        self.name=name
        self.dob=datetime.strptime(dob,'%Y-%m-%d')
    def calculate_age(self):
        today=datetime.today()
        age=today.year-self.dob.year
        if (today.month,today.date)<(self.dob.month,self.dob.day):
            age-=1
        return age
name=input("Enter the name:")
dob=input("Enter the DOB")
p=Person(name,dob)
age=p.calculate_age()
if age>=18:
    print("Eligible for voting")
else:
    print("Not eligible")
