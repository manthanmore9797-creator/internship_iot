#Q2.Create a class Car with attributes: brand and model.
#Add a method to display car details

class car:
    def __init__(self,brand,model):
        self.brand = brand
        self.model = model

    def car_details(self):
        print("Car Brand is :",self.brand)
        print("Car Model is :",self.model)
        
p1 = car("Rolls Royce Ghost","Rolls Royce")
p1.car_details()