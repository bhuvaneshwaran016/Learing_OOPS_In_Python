"Using Inheritance for vechile action and that function in OOPS Concept"

class vehicle:
    def __init__(self):
        print("Vehicle Moving Through Driving")
    def gear(self,gears):
        self.vgears=gears
        print("\nvechile gears: ",self.vgears)
    def wheels(self,wheel):
        self.vwheels=wheel
        print("\nvechile wheets:",self.vwheels)
    def seat(self,seat):
        self.vseat=seat
        print("\nvechile seat:",self.vseat)

class car(vehicle):
    def start(self):
        print("car started")
class bike(vehicle):
    def start(self):
        print("Bike started")
s1=bike()
s1.start()
s1.gear(5)
s1.seat(2)
s1.wheels(2)

    
