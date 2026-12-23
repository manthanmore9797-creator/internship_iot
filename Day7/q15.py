#Q15.Use filter() to extract positive numbers from a list

numbers = [-5, -3, 4, 5, 7, -4, 9]
positive = lambda n :n > 0
Positive_list = list(filter(positive,numbers))
print(f"Orignal list : {numbers}")
print(f"Positive lst : {Positive_list}")