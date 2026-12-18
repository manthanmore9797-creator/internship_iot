def calculate(num):
    square = num**2
    cube = num**3
    return square,cube
num = int(input("Enter number :"))
s,c = calculate(num)

print("Square =", s)
print("cude =", c)
