#Q14.Given a list of strings, use filter() to keep only strings with length greater than 4.

Names = ["Ram", "Sham", "Rahul", "Manthan"]
result = list(filter(lambda n : len(n)>4 , Names))
print(result)