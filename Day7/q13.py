#Q13.Use filter() to extract numbers greater than 50 from a list.

numbers = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
greater = lambda n : n > 50
greater_list = list(filter(greater,numbers))
print(f"Orignal List : {numbers}")
print(f"Even number list : { greater_list }")