#INVENTORY SYSTEM

#This list will store all the items
inventory = []

#PART 1: Add a new item
def add_item():
    name = input("Enter item name: ")
    price = float(input("Enter item price: "))
    quantity = int(input("Enter item quantity: "))

    #Store the item as a dictionary
    item = {
        "name": name,
        "price": price,
        "quantity": quantity
    }

    inventory.append(item)
    print("Item added successfully!")