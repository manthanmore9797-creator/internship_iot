#Q10.Create a class Book with title and author.
#Add a method to display book details

class Book:
    def __init__(self,title,author):
        self.title = title
        self.author = author
    def display(self):
        print("Title is :", self.title)
        print("Author is :",self.author)
b1 = Book("Marval","Stan lee")
b1.display()

        