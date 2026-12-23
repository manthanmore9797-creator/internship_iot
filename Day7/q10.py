#Q10.Given a list of prices, use map() to apply a 10% discount to 
#each price

prices = [10000, 200000, 30000, 40000, 50000]
discount = lambda n : n * 0.10
discount_list = list(map(discount,prices))
print(f"Prices of list : {prices}")
print(f"Discount list : {discount_list}")