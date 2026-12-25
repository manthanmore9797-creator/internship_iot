#Q8.Given two lists of equal length, use map() to create 
# a new list containing the sum of corresponding

n1 = [10,20,30]
n2 = [40,40,50]
result = list(map(lambda a,b : a+b, n1,n2))
print(result)