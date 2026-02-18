class Vehicle:
    def drive(self):
        print("Driving a vehicle")
class Car(Vehicle):
#def drive(self):
# print("Repairing a car")
    pass
vehicle=Vehicle()
vehicle.drive()
car=Car()
car.drive()
