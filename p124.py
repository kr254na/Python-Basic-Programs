class Decihex:
    def __init__(self):
        self.num=0
        self.hex=""
    def get_num(self):
        self.num=int(input("Enter the dcimal number:"))
    def convert(self):
        num=self.num
        hexnum=""
        while num>15:
            d=num%16
            num//=16
            if d<10:
                hexnum+=str(d)
            elif d==10:
                hexnum+='A'
            elif d==11:
                hexnum+='B'
            elif d==12:
                hexnum+='C'
            elif d==13:
                hexnum+='D'
            elif d==14:
                hexnum+='E'
            else:
                hexnum+='F'
        if num<10:
            hexnum+=str(num)
        elif num==10:
            hexnum+='A'
        elif num==11:
           hexnum+='B'
        elif num==12:
            hexnum+='C'
        elif num==13:
            hexnum+='D'
        elif num==14:
            hexnum+='E'
        else:
            hexnum+='F'
        for i in range(len(hexnum)-1,-1,-1):
            self.hex+=hexnum[i]
    def display(self):
        print(f"Hexadecimal Equivalent:{self.hex}")
num=Decihex()
num.get_num()
num.convert()
num.display()
        
