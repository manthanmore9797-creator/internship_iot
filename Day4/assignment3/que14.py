#Q14. Write a function that takes a number and returns the reverse of the number.

def reverse(num):
    rev = 0
    while num > 0:
        digit = num % 10
        rev = rev * 10 + digit
        num = num// 10
    return rev
num = int(input("Enter the number:"))
print("Revers number =",reverse(num))

