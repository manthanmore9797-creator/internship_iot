#Q17.Given a list of numbers, use filter() to keep only multiples 
#of 5.
numbers = [1, 25, 3, 40, 5, 12, 23, 8, 45, 10]
mul = lambda n : n % 5 == 0
multiples_list = list(filter(mul,numbers))
print(multiples_list)