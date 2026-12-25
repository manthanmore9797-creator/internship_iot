#Q15.
#Given a list of numbers, use filter() to extract negative numbers.

numbers = [1, -21, -43, 40, 50, -69, 77, 58]
result = list(filter(lambda n : n<0,numbers))
print(result)