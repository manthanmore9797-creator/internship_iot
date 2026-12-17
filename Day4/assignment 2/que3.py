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