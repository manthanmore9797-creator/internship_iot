#7.Create a set containing the squares of numbers from 1 to 10.
squares = set()
for i in range(1, 11):
    squares.add(i ** 2)
print("Squares",squares)
