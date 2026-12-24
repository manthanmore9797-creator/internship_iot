#Q16.Create a class Student with name.
#Create a class Classroom that stores a list of students.
#Add a method to display all student names.

class student:
    def __init__(self, name):
        self.name = name

class Classroom:
    def __init__(self, students):
        self.stdents = students

    def display(self):
        for s in self.students:
            print(s.name)

s1 = student("Ram")
s2 = student("Sham")
s3 = student("Om")

c1 = Classroom([s1,s2,s3])

c1.display()