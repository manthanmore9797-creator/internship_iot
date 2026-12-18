#Q18. Write a program to remove duplicate elements from a list.

a = [10,20,10,30,40,30]
b =[]
for i in a:
    if i not in b:
        b.append(i)
print("List without duplicates :",b)