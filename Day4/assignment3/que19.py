#Q19. Write a function that takes a string and returns whether it is a palindrome

def string_palindrome(text):
    if text == text[::-1]:
        return "palindrome"
    else:
        return "Not pakindrome"
text = input("Enter a string: ")
print(string_palindrome(text))