#Q20. Write a function that takes two numbers and an operator (+, -, *, /) and returns the 
#calculated result.

def calculator(a,b,op):
    if op == "+":
        return a + b
    elif op == "-":
        return a - b
    elif op == "*":
        return a * b
    elif op == "/":
        if b!=0:
            return a/b
        else:
            return "Cannot divide by zero"
    else:
        return "Invalid operator"
a = float(input("Enter first number :"))
b = float(input("Enter second number :"))
op = input("Enter operator(+, -, *, /):")

print("result =", calculator(a, b, op))


