#Q13. Write a program to reverse a list without using slicing or reverse().

a = [10, 20, 30, 40, 50]
b = []

for i in range(len(a)-1, -1, -1):
    b.append(a[i])

print("Reversed list:", b)
