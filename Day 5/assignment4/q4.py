#Q4. Write a program to find the largest element in a list without using max().

a =[11,22,33,44,55]
largest = a[0]
for i in a:
    if i > largest:
        largest = i
print("Largest elment: ",largest)
