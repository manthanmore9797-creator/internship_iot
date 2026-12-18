#Q11. Write a program to create a new list containing only even numbers from an existing list.

a = [10,15,20,25,30]
b = []
for i in a:
    if i % 2 == 0:
        b.append(i)
print("Even number list :",b)