#Q13.
#Given a list of numbers, use filter() to extract numbers greater than 50


numbers = [1, 21, 43, 40, 50, 69, 77, 58]
result = list(filter(lambda n : n>50,numbers))
print(result)