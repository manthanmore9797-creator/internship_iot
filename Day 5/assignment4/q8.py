#Q8. Write a program to count positive and negative numbers in a list.

num=[10,-4,-3,9,6]
positive = 0
negative = 0
for i in num:
    if i>0:
        positive = positive+1
    elif i<0:
        negative = negative+1
print("Positive Number :",positive)
print("Negative Number :",negative)