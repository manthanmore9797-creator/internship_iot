#Q20.Create a class Product with name and price.
#Create a class Order that contains multiple products.
#Add a method to calculate the total order amount

class product:
    def __init__(self, name, price):
        self.name = name
        self.price = price 

class order:
    def __init__(self):
        self.products = []

    def add_product(self, product):
        self.products.append(product)

    def total_amount(self):
        total = 0
        for product in self.products:
            total= total + product.price
        return total

p1 = product("Mobile",15000)
p2 = product("Charger",500)
p3 = product("Headphones",1000)

o = order()

o.add_product(p1)
o.add_product(p2)
o.add_product(p3)

print("Total Oder Amount : ",o.total_amount())
