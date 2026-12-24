
#Q19.From a list of strings, use filter() to select strings longer than 3 characters, then use map() to convert
#them to uppercase.

Names = ["Ram", "Sam", "Rahul", "Manthan", "Prasad","Om"]
filtered = list(filter(lambda n : len(n)>3, Names))
result = list(map(str.upper,filtered))
print(f"Orignal list : {Names}")
print(result)