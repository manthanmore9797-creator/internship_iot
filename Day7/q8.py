#Q8.Use map() to add 5 to every element in a list

numbers = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]

result = list(map(lambda n : n + 5, numbers))
print(result)