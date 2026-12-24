#Q1.Create a class Person with attributes: name and age.
#Create an object and print its details.

class person:
    def __init__(self,name,age):
        self.name = name
        self.age = age

        
    def Display_details(self):
        print("Name is :",self.name)
        print("Age is :",self.age)


p1 = person("Manthan",20)
p1.Display_details()
        