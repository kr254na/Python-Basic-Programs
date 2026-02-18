class Point:
    def __init__(self,x,y):
        self.x=x
        self.y=y
    def __str__(self):
        return f"({self.x},{self.y})"
class Location:
    def __init__(self,location,destination):
        self.location=location
        self.destination=destination
    def reflect_dest_x_axis(self):
        reflected_point=Point(self.destination.x,-self.destination.y)
        print(f"Reflection of destination {self.destination} across x-axis is {reflected_point}")

x1=int(input("Enter the x coordinate of location:"))
y1=int(input("Enter the y coordinate of location:"))
x2=int(input("Enter the x coordinate of destination:"))
y2=int(input("Enter the y coordinate of destination:"))
loc=Point(x1,y1)
dest=Point(x2,y2)
location=Location(loc,dest)
location.reflect_dest_x_axis()
    
