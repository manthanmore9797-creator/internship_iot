def voting(age):
    if age >= 18:
        return "Eligible for voting"
    else:
        return"not eligible for voting"
age = int(input("Enter your age :"))
print(voting(age))