inventory = []


def show_menu():
    print("\n=== Inventory Manager ===")
    print("1. Add item")
    print("2. View all items")
    print("3. Update an item")
    print("0. Exit")


def add_item():
    name = input("Name: ").strip()
    if not name:
        print("Name cannot be empty.")
        return
    try:
        price = float(input("Price: "))
        quantity = int(input("Quantity: "))
    except ValueError:
        print("Price must be a number and quantity a whole number.")
        return
    if price < 0 or quantity < 0:
        print("Price and quantity cannot be negative.")
        return
    inventory.append({"name": name, "price": price, "quantity": quantity})
    print(f"Added {name}.")
    
def view_items():
    if not inventory:
        print("Inventory is empty")
        return
    print(f"\n{'Name': <20}{'Price': >10}{'Qty': >8}")    
    print("-" * 38)
    for item in inventory:
        print(f"{item['name']:<20}{item['price']:>10.2f}{item['quantity']:>8}")    
        
def update_stock():
    name = input("Pick item to update: ").strip().lower()
    for item in inventory:
        if item["name"].lower() == name:
            try:
                new_qty = int(input(f"New quantity(current {item['quantity']}): "))
            except ValueError:
                print("Quantity must be a whole number.")
                return
            if new_qty < 0:
                print("Quantity cannot be negative.")
                return
            item["quantity"] = new_qty
            print(f"{item['name']} now has {new_qty} in stock.")        
            return
        print("Item not found")
        


def main():
    while True:
        show_menu()
        choice = input("Choose Option: ").strip()
        if choice == "1":
            add_item()
        elif choice == "2":
            view_items()    
        elif choice == "3":
            update_stock()    
        elif choice == "0":
            print("Goodbye")
            break
        else:
            print("Invalid choice.")


if __name__ == "__main__":
    main()