#Q1. Write a function show_details() that accepts name, age, and city as arguments.
#Display all details.
#If age is less than 18, print "Minor".
#If age is between 18 and 59, print "Adult".
#If age is 60 or above, print "Senior Citizen".
#Convert the city name to uppercase before displaying it.

def show_details(Name ,age ,city ) :
    (print("Enter your name :",Name))
    print("Enter your age :",age)
    print("Enter your city : ",city.upper())
    if age < 18:
        print("you are minor",)
    elif age  <= 59:
        print("you are Adult")
    else:
        print("you are Senior Citizen")
Name = str(input("Enter your name :"))
age = int(input("Enter your age :"))
city = str(input("Enter your city :"))

show_details(Name ,age ,city )