#Q6.Given two lists of numbers, use map() to create a new list containing the 
# sum of corresponding elements
a = [ 10,20,30,40,50]
b = [60,70,80,90,99]
added_list = list(map(lambda x , y : x + y, a,b))
print(f"list A = {a}")
print(f"list B = {b}")
print(f"Added list : {added_list}")