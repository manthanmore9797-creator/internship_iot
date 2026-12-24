#Q11.Create a class Engine with attribute power.
#Create a class Car that has an Engine object.
#Display car and engine details.


class Engine:
    def __init__(self,power):
        self.power = power

class car:
    def __init__(self,brand,engine):
        self.brand = brand
        self.engine = engine

    def display(self):
        print("Car :",self.brand)
        print("Engine power :",self.engine.power)

e1 = Engine("700 HP")
c1 = car("Ferrari",e1)
c1.display()