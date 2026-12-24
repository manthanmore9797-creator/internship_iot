#Q18.Create a class Employee with name and salary.
#Create a class Company that stores multiple employees.
#Add a method to display all employee details


class Employee:
    def __init__(self,name,salary):
        self.name = name
        self.salary = salary

class company:
    def __init__(self):
        self.employees = []

    def add_employee(self, emp):
        self.employees.append(emp)


    def display(self):
        for emp in self.employees:
            print("Name:", emp.name)
            print("Salary:", emp.salary)
            print("----------------")


e1 = Employee("Rahul", 30000)
e2 = Employee("Amit", 40000)
e3 = Employee("Priya", 50000)

c = company()

c.add_employee(e1)
c.add_employee(e2)
c.add_employee(e3)

c.display()