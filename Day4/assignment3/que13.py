#Q13. Write a function that takes a number and returns the count of digits in the number
def count_digit(num):
    count =0
    num=abs(num)
    if num==0:
        return 1
    while num >0:
        count = count+1
        num = num//10
    return count
num = int(input("Enter the Number :"))
print("Total digit =",count_digit(num))