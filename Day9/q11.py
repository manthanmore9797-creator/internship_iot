#Q11.
#Given a list of integers, use filter() to extract all 
# even numbers.

numbers = [1, 2, 3, 4, 5, 6, 7, 8]
result = list(filter(lambda n : n%2 == 0,numbers))
print(result)