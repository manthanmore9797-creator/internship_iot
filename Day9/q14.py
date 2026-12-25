#Q14.
#Given a list of numbers, use filter() to extract numbers divisible by 3.


numbers = [1, 21, 43, 40, 50, 69, 77, 58]
result = list(filter(lambda n : n%3,numbers))
print(result)