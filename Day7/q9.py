#Q9.Use map() to calculate the cube of each number in a list.
numbers = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
cube = lambda n : n ** 3
cube_list = list(map(cube,numbers))
print(cube_list)