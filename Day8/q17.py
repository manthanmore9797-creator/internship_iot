#Q17.Create a class Item with name and price.
#Create a class Cart that contains multiple items.
#Add a method to calculate total price.

class Item:
    def __init__(self, name, price):
        self.name = name
        self.price = price

class Cart:
    def __init__(self, items):
        self.items = items

    def total_price(self):
        total = 0

        for i in self.items:
            total = total + i.price

        return total

i1 = Item("Apple", 100)
i2 = Item("Mango", 50)
i3 = Item("Banana", 30)

c1 = Cart([i1, i2, i3])

print("Total Price:", c1.total_price())