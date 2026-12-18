def triangle(a, b, c):
    if a + b > c and a + c > b and b + c > a:
        return "Valid Triangle"
    else:
        return "Invalid Triangle"
a = int(input("Enter first side: "))
b = int(input("Enter second side: "))
c = int(input("Enter third side: "))

print(triangle(a, b, c))