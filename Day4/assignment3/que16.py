#Q16. Write a function that takes a list of numbers and returns the sum of all even numbers.

def even_sum(numbers):
    total=0
    for i in numbers:
        if i%2==0:
            total = total + i
    return total
n =int(input("Enter how many Number :"))
numbers =[]
for i in range (n):
    num = int(input("Enter the Number :"))
    numbers.append(num)
print("Sum of Even numbers = ",even_sum(numbers))
