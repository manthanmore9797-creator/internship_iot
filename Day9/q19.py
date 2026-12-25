
#Q19.
#From a list of numbers, use filter() to select numbers greater 
# than 10, then use map() to double them.


numbers = [1, 21, 43, 40, 50, 69, 77, 58]
filtered = list(filter(lambda n : n>10,numbers))
result = list(map(lambda n : n*2,filtered))
print(result)