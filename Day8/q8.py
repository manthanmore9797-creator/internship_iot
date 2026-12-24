#Q8.Create a class Temperature with a Celsius value.
#Add a method to convert it to Fahrenheit

class temprature:
    def __init__(self,celsius):
        self.celsius = celsius
    def convert(self):
        return(self.celsius * 1.8) + 32
t1 = temprature(50)
print("Fahrenheit :",t1.convert)