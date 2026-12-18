#Q7. Write a program to count how many odd numbers are present in a list.

a =[10,15,20,25,30]
count = 0
for i in a:
    if i % 2 != 0:
        count = count + 1
print("odd numbers :",count)