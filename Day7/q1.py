#Use map() to create a new list containing the square of each number from a given list.

def fun():
    numbers_list  = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]

    sqr = lambda n : n ** 2
    sqr_list = list(map(sqr,numbers_list))

    print(f"numbers_list ={numbers_list}")
    print(f"sqr_list = {sqr_list}")
fun()