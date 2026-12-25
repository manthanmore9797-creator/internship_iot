#Q3.Given a list of temperatures in Celsius, use map() to convert them into Fahrenheit.
#Formula: F = (C × 9/5) + 32

Temp = [47,10,27,34]
result = list(map(lambda c : (c * 9/5) + 32,Temp))
print(result)