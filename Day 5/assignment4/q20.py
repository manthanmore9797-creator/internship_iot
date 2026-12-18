#Q20. Write a program to find the second largest element in a list.

a = [10, 50, 30, 20, 40]
largest = a[0]
second = None
for i in a:
    if i > largest:
        second = largest
        largest = i
    elif i != largest:
        if second == None or i > second:
            second = i
if second == None:
    print("Second largest does not exist")
else:
    print("Second largest:", second)