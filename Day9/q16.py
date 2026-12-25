#Q16.
#Given a list of strings, use filter() to keep only strings with length greater than 4

words = ["apple", "cat", "banana", "dog", "mango", "hi"]
result = list(filter(lambda s: len(s) > 4, words))
print(result)