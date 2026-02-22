#parent class-main class
class Vehicle:
    #constructor-assign values to the class
    def __init__(self,name,max_speed,mileage):
        self.name=name
        self.max_speed=max_speed
        self.mileage=mileage
        #method-display the vehicle's details
    def display_details(self):
            print("\n Vehicle Details:")
            print("Name:",self.name)
            print("Maximum Speed:",self.max_speed)
            print("Mileage",self.mileage)
#Child class-inheritance
class Bus(Vehicle):
    #inherit everything from vehicle
    pass
#user input

print("Enter details for the bus")
name = input("Enter Vehicle Name:")
max_speed = input("Enter Maximum Speed (km/h):")
mileage = input("Enter Mileage (km/l):")
#Creating object for the bus class
school_bus = Bus(name, max_speed, mileage)
#Displaying details
school_bus.display_details()