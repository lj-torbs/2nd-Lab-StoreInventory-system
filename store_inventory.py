items = []

def add_item():
    name = input("Enter an Item Name: ")
    price = float(input("Enter an Item Price: "))
    quantity = int(input("Enter Quantity: "))

    item = {
        "name": name,
        "price": price,
        "quantity": quantity
    }

    items.append(item)

    print(f"{name} Successfully Added!")
    
def view_items():
    if not items:
        print("No Items were Added")
    else:
        for item in items:
            print(f"Name: {item['name']}")
            print(f"Price: {item['price']}")
            print(f"Quantity: {item['quantity']}")
            print("-------------------")
            
def update_stock():
    search_name = input("Enter item name to update: ")

    for item in items:
        if item["name"].lower() == search_name.lower():
            new_quantity = int(input("Enter new quantity: "))

            item["quantity"] = new_quantity

            print(f"{item['name']} stock updated successfully!")
            return

    print("Item not found")
    
               
while True:
    print("\n===== STORE INVENTORY =====")
    print("1. Add Item")
    print("2. View Items")
    print("3. Update Stock")
    print("0. Exit")

    choice = input("Enter choice: ")

    if choice == "1":
        add_item()
        
    elif choice == "2":
        view_items()
        
    elif choice == "3":
        update_stock()

    elif choice == "0":
        print("Good Bye!")
        break

    else:
        print("Invalid choice!")