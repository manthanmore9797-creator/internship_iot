def leap_year(year):
    if year % 400 ==0:
        return "Leap year"
    elif year % 100==0:
        return  "not Leap year"
    elif year % 4==0:
        return "Leap year"
    else:
        return "Not a Leap Year"
year = int(input("Enter year :"))
print(leap_year(year))