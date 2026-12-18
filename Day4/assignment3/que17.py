#Q17. Write a function that takes a list and returns the largest element without using max().


def largest(numbers):
    big = numbers[0]
    for i in numbers:
        if i > big :
            big = i
    return big
numbers = [10,15,20,25,30]
print("Largrst Number = ",largest(numbers))