class vehicle:
    def __init__(self,move):
        self.move=move

class Car:
    def move(self):
        return "driving"
    
class Plane:
    def move(self):
        return "flying"
    
#Polymorphism
for vehicle in [Car(), Plane()]:
    print(vehicle.move())