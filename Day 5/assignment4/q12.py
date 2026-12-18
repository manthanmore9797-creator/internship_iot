#Q12. Write a program to create a new list containing only numbers greater than 10.

a = [5,10,2,13,4]
b = []
for i in a:
    if i>10:
        b.append(i)
print("New list:",b)