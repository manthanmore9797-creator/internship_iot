#Q18. Write a function that takes a string and returns the count of vowels in the string.

def count_vowels(text):
    count = 0
    for i in text:
        if i.lower() in "aeiou":
            count = count + 1
    return count
text = input("Enter a string: ")
print("Total vowels =",count_vowels(text))