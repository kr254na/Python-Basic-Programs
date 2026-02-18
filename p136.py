from datetime import datetime
class Item:
    def __init__(self,mfg_date,exp_date):
        if mfg_date>exp_date:
            print("Invalid")
        else:
            self.mfg_date=datetime.strptime(mfg_date,"%Y-%m-%d")
            self.exp_date=datetime.strptime(exp_date,"%Y-%m-%d")
    def expiry(self):
        today=datetime.today()
        years=self.exp_date.year-today.year
        months=self.exp_date.month-today.month
        days=self.exp_date.day-today.day
        if days<0:
            months-=1
            days+=(self.mfg_date.replace(month=self.mfg_date.month%12+1,day=1)-self.mfg_date).days
        if months<0:
            years-=1
            months+=12
        if days==0 and months==0 and years==0:
            print("Item expired")
        else:
            print(f"{years} years {months} months and {days} days left for expiry")
mfg_date=input("Enter the manufactured date:")
exp_date=input("Enter the expiry date:")
ob=Item(mfg_date,exp_date)
ob.expiry()
