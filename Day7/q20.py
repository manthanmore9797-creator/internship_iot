#Q20.Given a list of numbers, use filter() to select numbers 
#greater than 10, then use map() to double them.

numbers = [5,10,15,20,30]
filtered = list(filter(lambda n : n>10, numbers))
result = list(map(lambda n : n * n, filtered))
print(f"Orignal list : {numbers}")
print(f"greater than 10 :{filtered}")
print (f"Double list : {result}")