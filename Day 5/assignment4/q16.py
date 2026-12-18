#Q16. Write a program to find common elements between two lists.

a = [10, 20, 30, 40]
b = [20, 40, 50, 60]
c = []
for i in a:
    if i in b and i not in c:
        c.append(i)
print("Common element: ",c)