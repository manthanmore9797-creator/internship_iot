def maximum():
    a = int(input("Enter first number: "))
    b  = int(input("Enter second number: "))
    c = int(input("Enter third numer: "))
    if a >= b and a >= c:
        print("Maximum Number = ", a)
    elif b >= a and b >= c:
        print("Maximum Number = ", b)
    else:
        print("Maximum Number = ", c)
maximum()