#Q11. Write a function that takes a number n and returns the sum of numbers from 1 to n.

def total_number(n):
    sum = 0
    for i in range (1, n+1):
        sum = sum+i
    return sum
n = int(input("Enter the Number :"))
print("Sum = ",total_number(n))