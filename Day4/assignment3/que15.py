#Q15. Write a function that takes a number and returns whether it is a palindrome.

def palindrome(num):
    num1 = num
    rev = 0
    while num>0:
        digit = num%10
        rev = rev * 10 + digit
        num = num // 10
    if num1 ==rev:
        return "palindrome number"
    else:
        return"Not palindrome"
num = int(input("Enter the Number :"))
print(palindrome(num))