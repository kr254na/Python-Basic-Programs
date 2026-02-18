class student:
    def __init__(self,sid,name,marks):
        self.sid=sid
        self.name=name
        self.marks=marks
    def __gt__(self,other):
        if self.marks>other.marks:
            return True
        else:
            return False
    def __lt__(self,other):
        if self.marks<other.marks:
            return True
        else:
            return False
s1=student(1,"Krishna",19)
s2=student(2,"Jai",16)
print(s1<s2)
