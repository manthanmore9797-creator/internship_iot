#Q11.Use filter() to create a list of even numbers from a given list.

numbers = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
even = lambda n : n % 2 == 0
even_list = list(filter(even,numbers))
print(f"Orignal List : {numbers}")
print(f"Even number list : { even_list }")