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

#PART 2: View all items
def view_items():
    if len(inventory) == 0:
        print("Inventory is empty.")
    else:
        print("--- INVENTORY LIST ---")

        for item in inventory:
            print("Name:", item["name"])
            print("Price:", item["price"])
            print("Quantity:", item["quantity"])        
            print("-------------------")
            
#PART 3: Update the stock of an item
def update_stock():
    name = input("Enter item name to update: ")

    for item in inventory:
        if item["name"].lower() == name.lower():
            quantity = int(input("Enter new quantity: "))

            item["quantity"] = quantity
            print("Stock updated successfully!")
            return

    print("Item not found.")

#PART 4: Main Menu
if __name__ == "__main__":
 while True:    
    print("==== INVENTORY MENU ====")
    print("1. Add New Item")
    print("2. View All Items")
    print("3. Update Stock")
    print("4. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        add_item()

    elif choice == "2":
        view_items()

    elif choice == "3":
        update_stock()

    elif choice == "4":
        print("Thank you for using the Inventory System!")
        break

    else:
        print("Invalid choice. Please try again.")