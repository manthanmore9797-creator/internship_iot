#Q10. Write a program to count the frequency of a given element in a list.

a=[10,20,10,50,10]
n=int(input("Enter the number:"))
count=0
for i in a:
    if i == n:
        count = count + 1
print("Frequency:",count)