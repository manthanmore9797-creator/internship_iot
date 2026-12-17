year = int(input("Enter a year: "))
if year % 400 == 0:
    print("This is Leap year")
elif year % 100 == 0:
    print("this is not Leap year")
elif year % 4 == 0:
    print("this is leap year")
else:
    print("this is not Leap year")