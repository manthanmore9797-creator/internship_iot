#Q19. Write a program to check whether a list is sorted in ascending order.

a = [10, 20, 30, 40, 50]
sorted = True
for i in range(len(a)-1):
    if a[i] > a[i+1]:
        sorted = False
        break
if sorted:
    print("List is sorted")
else:
    print("List is not sorted")