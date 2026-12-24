#Q17.Create a class Item with name and price.
#Create a class Cart that contains multiple items.
#Add a method to calculate total price.

class Item:
    def __init__(self, name, price):
        self.name = name
        self.price = price

class Cart:
    def __init__(self):
        self.items = []

    def add_item(self, item):
        self.items.append(item)

    def total_price(self):
        total = 0
        for item in self.items:
            total = total + item.price
        return total

i1 = Item("Laptop", 50000)
i2 = Item("Mouse", 500)
i3 = Item("Keyboard", 1000)

c = Cart()

c.add_item(i1)
c.add_item(i2)
c.add_item(i3)

print("Total Price:", c.total_price())