from abc import ABC,abstractmethod
class Polygon(ABC):
    @abstractmethod
    def get_dimensions(self):
        pass
    def calculate_area(self):
        pass
class Rectangle(Polygon):
    def __init__(self):
        self.length=0
        self.breadth=0
    def get_dimensions(self):
        self.length=float(input("Enter the length of the rectangle:"))
        self.breadth=float(input("Enter the breadth of the rectangle:"))
    def calculate_area(self):
        return self.length*self.breadth
class Triangle(Polygon):
    def __init__(self):
        self.base=0
        self.height=0
    def get_dimensions(self):
        self.base=float(input("Enter the base of the triangle:"))
        self.height=float(input("Enter the height of the triangle:"))
    def calculate_area(self):
        return 0.5*self.base*self.height
while True:
    ch=int(input('''Enter 1 for rectangle
Enter 2 for triangle
Enter your choice:'''))
    if ch==1:
        r=Rectangle()
        r.get_dimensions()
        print(f"The area of rectangle is : {r.calculate_area()}")
    elif ch==2:
        t=Triangle()
        t.get_dimensions()
        print(f"The area of triangle is : {t.calculate_area()}")
    else:
        break


        


              
    
