# Q12.Use filter() to create a list of odd numbers from a given list

numbers = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
odd = lambda n : n % 2!= 0
odd_list = list(filter(odd,numbers))
print(f"Orignal List : {numbers}")
print(f"Even number list : { odd_list }")