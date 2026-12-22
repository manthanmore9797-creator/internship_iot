#4. Unique Student Attendance
# Create two sets representing students attending classes on
#Monday and Tuesday.
# Find students who attended both days.
# Find students who attended only Monday.
# Find students who attended only Tuesday.

monday = {"Shlok", "Priya ","Amit","Rahul"}
tuesday = {"Priya","Shlok","Rohan","kiran"}
print("Both Days:",monday & tuesday)
print("Only Monday:",monday - tuesday)
print("Only tuesday",tuesday - monday)