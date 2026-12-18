
a = int(input("Enter Marks of subject 1 :"))
b = int(input("Enter Marks of subject 2 :"))
c = int(input("Enter Marks of subject 3 :"))

average = (a + b + c) / 3

print("Average Marks : ",average)

if average >= 90 :
    print("A Grade")
elif average >= 80:
    print("B Grade")
elif average >= 70:
    print("C Grade")
elif average >= 60:
    print("D Grade")
else:
    print("F Grade")