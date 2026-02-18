class Average:
    def __init__(self):
        print("Welcome")
    @staticmethod
    def avg(a=None,b=None,c=None,d=None,e=None):
        if a!=None and b!=None and c!=None and d!=None and e!=None:
            print((a+b+c+d+e)/5)
        elif a!=None and b!=None and c!=None and d!=None:
            print((a+b+c+d)/4)
        elif a!=None and b!=None and c!=None:
            print((a+b+c)/3)
        elif a!=None and b!=None:
            print((a+b)/2)
        elif a!=None:
            print(a)
        else:
            print("Invalid")
a=Average()
a.avg(2,4,3)
avg(2,3)
