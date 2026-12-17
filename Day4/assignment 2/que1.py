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