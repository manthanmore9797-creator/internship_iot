#Q10.Given a list of numbers, use map() to return a list 
# where each number is multiplied by 5.


numbers = [1, 2, 3, 4, 5, 6, 7, 8]
result = list(map(lambda n : n * 5,numbers))
print(result)