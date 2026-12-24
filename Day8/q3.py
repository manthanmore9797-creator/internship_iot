#Q3.Create a class Rectangle with length and width.
#Add a method to calculate and return the area.

class rectangle:
    def __init__(self,length:float,width:float):
        self.length = length
        self.width = width
    def area_detail(self):
        return self.length * self.width
area = rectangle(10,5)
print("Area of Rectangle :",area.area_detail())