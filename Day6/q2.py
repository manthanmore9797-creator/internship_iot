#2. Product Inventory
# Create a dictionary containing product names and quantities.
# Allow the user to purchase products.
# Reduce the available quantity.
# Display products that are out of stock

products = {
    "Apple": 10,
    "Banana": 5,
    "Mango": 8
}

print("Available Products:", products)

name = input("Enter product name: ")
qty = int(input("Enter quantity: "))

if name in products:
    if qty <= products[name]:
        products[name] = products[name] - qty
        print("Purchase successful")
    else:
        print("Insufficient stock")
else:
    print("Product not found")

print("Updated Products: {}".format(products))
print("Out of stock products:")

for name in products:
    if products[name] == 0:
        print("{}".format(name))