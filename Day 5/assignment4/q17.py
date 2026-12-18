#Q17. Write a program to merge two lists into a single list.
a = [10,20,30]
b = [40,50,60]
c=[]
for i in a:
    c.append(i)
for i in b:
    c.append(i)
print("Merged list :",c)