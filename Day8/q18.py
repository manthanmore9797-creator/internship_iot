#Q18.Create a class Employee with name and salary.
#Create a class Company that stores multiple employees.
#Add a method to display all employee details


class Employee:
    def __init__(self, name, salary):
        self.name = name
        self.salary = salary

class Company:
    def __init__(self, employees):
        self.employees = employees

    def display(self):
        for e in self.employees:
            print("Name:", e.name)
            print("Salary:", e.salary)

e1 = Employee("Rahul", 25000)
e2 = Employee("Amit", 30000)

c1 = Company([e1, e2])

c1.display()