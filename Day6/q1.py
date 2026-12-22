#1. Student Information
# Create a dictionary containing a student's name, age, roll
#number, and marks.
# Display all the details.
#Update the student's marks.
#Add a new key called grade.


student = {
    "name": "Manthan",
    "age": 21,
    "roll_number": 99,
    "marks": 82
}

print("Student Details:")

for key, value in student.items():
    print(f"{key} : {value}")

student["marks"] = 97
student["grade"] = "A"
print("\nUpdated Student Details:")

for key, value in student.items():
    print(f"{key} : {value}")