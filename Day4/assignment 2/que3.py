#Q3. Write a function student_result(name, marks) that accepts student name and marks and
#prints whether the student has passed. Consider marks ≥ 40 as passing.

def student_result():
    print("Student Name :",name)
    print(" Marks :", marks)
    if marks >= 40:
        print("you are Pass")
    else:
        print("you are fail")
name = input("Enter your name :")
marks = int(input("Enter your marks"))

student_result()