#Q12.Create a class Author with name.
#Create a class Book that has an Author object.
#Display book and author details.

class Author:
    def __init__(self,name):
        self.name = name

class Book:
    def __init__(self,title,author):
        self.title = title
        self.author =author

    def display(self):
        print("Book :",self.title)
        print("Author :",self.author.name)

a1 = Author ("Stan Lee")
b1 = Book ("Marval",a1)

b1.display()
