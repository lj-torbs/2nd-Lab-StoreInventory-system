inventory = []

def add_item():
    name = input("Enter item name: ").strip()
    price = float(input("Enter item price: "))
    qty = int(input("Enter item quantity: "))
    inventory.append({"name": name, "price": price, "qty": qty})
    print(f"Added {name} (x{qty}) at P{price:,.2f}!\n")

def view_items():
    if not inventory:
        print("No items in inventory yet.\n")
        return
    print("\n--- Current Inventory ---")
    for idx, item in enumerate(inventory, start=1):
        print(f"{idx}. {item['name']} | Price: P{item['price']:,.2f} | Qty: {item['qty']}")
    print()

def search_item():
    query = input("Enter item name to search: ").strip().lower()
    matches = [item for item in inventory if query in item["name"].lower()]
    if not matches:
        print(f"No items found matching '{query}'.\n")
        return
    print("\n--- Search Results ---")
    for idx, item in enumerate(matches, start=1):
        print(f"{idx}. {item['name']} | Price: P{item['price']:,.2f} | Qty: {item['qty']}")
    print()

def main():
    while True:
        print("=== Store Inventory Menu ===")
        print("1. Add a new item")
        print("2. View all items")
        print("3. Search item by name")
        print("0. Exit")
        choice = input("Choose an option: ").strip()

        if choice == "1":
            add_item()
        elif choice == "2":
            view_items()
        elif choice == "3":
            search_item()
        elif choice == "0":
            print("Goodbye!")
            break
        else:
            print("Invalid choice. Try again.\n")

if __name__ == "__main__":
    main()
