class Circle:
    pie=3.14
    def __init__(self):
        self.radius=0
    def input(self):
        self.radius=float(input("Enter the radius of the circle:"))
    def area(self):
        print(f"Area of the circle : {Circle.pie*self.radius*self.radius}")
    def circumference(self):
        print(f"Circumference of the circle : {2*Circle.pie*self.radius}")
ob=Circle()
ob.input()
ob.area()
ob.circumference()
        
