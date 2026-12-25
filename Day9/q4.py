
#Q4.Given a list of prices, use map() to increase each 
# price by 10%.

prices = [1000,2000,3000,4000,5000]
result = list(map(lambda n : n + (n * 0.10)))
print(result)