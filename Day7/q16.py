#Q16.Use filter() to remove empty strings from a list.

Names = ["Ram", "Sham", "Rahul", "Manthan", " "]
result = list(filter(None,Names))
print(result)