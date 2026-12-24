#Q15.Create a class Teacher with name.
#Create a class Course that is associated with a Teacher.
#Display course and teacher details.

class Teacher:
    def __init__(self,name):
        self.name = name

class Course:
    def __init__(self,course_name,teacher):
        self.course_name = course_name
        self.teacher = teacher


    def display(self):
        print("Course:",self.course_name)
        print("Teacher:",self.teacher)

t1 = Teacher("Nisha")
c1 = Course("Python",t1)
c1.display()