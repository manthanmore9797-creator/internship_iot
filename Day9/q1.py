#Q1.Given a list of integers, use map() to create a new list 
# containing the square of each number

numbers = [2, 3, 4, 5, 6]
result = list(map(lambda n : n**2 , numbers))
print(result)