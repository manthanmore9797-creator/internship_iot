#Q12. Write a function that takes a number and returns its factorial.
def factorial_number(num):
    fact = 1
    for i in range(1,num+1):
        fact = fact*i
    return fact
num = int(input("Enter the Number :"))
print("Factorial = ",factorial_number(num))
