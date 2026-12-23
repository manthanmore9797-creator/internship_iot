#Q3.Use map() to multiply each element of a list by 10
def fun():
    numbers = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
    mul = lambda n : n * 10
    mul_list = list(map(mul,numbers))

    print(f"Orignal list = {numbers}")
    print(f"Multiply list = {mul_list }")
fun()