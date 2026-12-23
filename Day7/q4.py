#Q4.Given a list of temperatures in Celsius, use map() to convert them to Fahrenheit.
#Formula: F = (C × 9/5) + 32
def fun():
    celsius = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
    temp = lambda c : (c * 9/5) + 32
    temp_list = list(map(temp,celsius))

    print(f"Celsius = {celsius}")
    print(f"Temperature list is = {temp_list}")
fun()