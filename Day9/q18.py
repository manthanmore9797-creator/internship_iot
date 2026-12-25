#Q18.
#From a list of integers, use filter() to select even numbers, 
# then use map() to square them.

numbers = [1, 21, 43, 40, 50, 69, 77, 58]
filtered = list(filter(lambda n : n % 2==0,numbers))
result = list(map(lambda n : n**2,filtered))
print(result)