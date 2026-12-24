#Q4.Create a class Circle with radius.
#Add a method to calculate the area.

class circle:
    def __init__(self,radius):
        self.radius =radius
    def area(self):
        return 3.14 * self.radius * self.radius
c1 = circle(7)
print("Area of Circle is :",c1.area())