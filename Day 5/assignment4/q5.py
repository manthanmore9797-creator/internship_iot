#Q5. Write a program to find the smallest element in a list without using min().

a =[11,22,33,44,55]
smallest = a[0]
for i in a:
    if i < smallest:
        smallest = i
print("smallest no :",smallest)