#Q9. Write a program to check whether a given number exists in a list.

a =[11,33,44,55,99]
n=int(input("Enter number :"))
found = False
for i in a:
    if i == n:
        found = True
if found:
    print("Number exists")
else:
    print("Number dose not exist")