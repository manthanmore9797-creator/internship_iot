#Q5.Create a class Student with name and marks.
#Add a method to display student details.

class student:
    def __init__(self,name,marks):
        self.name = name
        self.marks = marks

    def student_details(self):
        print("Student Name :",self.name)
        print("Student Marks :",self.marks)

s1 = student("Manthan",97)
s1.student_details()