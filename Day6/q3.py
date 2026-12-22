# Student Marks Management System
# Store student names and their marks in a dictionary.
# Add new students.
# Search for a student.
# Update marks.
# Delete a student.
# Display the topper

students = {
    "shlok" : 77,
    "Manthan": 97,
    "Sahil": 88
}
students ["Rahul"] = 95
name = input("Enter student name to search: ")
if name in students:
    print("Marks:",students[name])
else:
    print("--Student not found--")
students["shlok"]=90
del students["Sahil"]
topper = max(students, key=students.get)
print("\nStudent Records:",students)
print("Topper:",topper)
print("Highest Marks:",students[topper])