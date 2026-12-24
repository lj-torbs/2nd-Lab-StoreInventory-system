
def add_item(items):
    name = input("Enter item name: ").strip()

    if not name:
        print("Item name cannot be empty.")
        return

    try:
        price = float(input("Enter item price: "))
        quantity = int(input("Enter item quantity: "))
    except ValueError:
        print("Invalid price or quantity.")
        return

    if price <= 0 or quantity < 0:
        print("Price must be positive and quantity cannot be negative.")
        return

    item = {
        "name": name,
        "price": price,
        "quantity": quantity
    }

    items.append(item)
    print(f"{name} added successfully!")


def search_item(items):
    search_name = input("Enter item name to search: ").strip().lower()

    if not search_name:
        print("Please enter an item name.")
        return

    found = False

    for item in items:
        if search_name in item["name"].lower():
            print(f"Name: {item['name']}")
            print(f"Price: P{item['price']:.2f}")
            print(f"Quantity: {item['quantity']}")
            found = True

    if not found:
        print("Item not found.")


def remove_item(items):
    name = input("Enter item name to remove: ").strip().lower()

    for item in items:
        if item["name"].lower() == name:
            items.remove(item)
            print(f"{item['name']} removed successfully!")
            return

    print("Item not found.")


def main():
    inventory = []

    while True:
        print("\n===== STORE INVENTORY SYSTEM =====")
        print("1. Add New Item")
        print("2. Search for Item")
        print("3. Remove Item")
        print("4. Exit")

        choice = input("Enter your choice: ").strip()

        if choice == "1":
            add_item(inventory)

        elif choice == "2":
            search_item(inventory)

        elif choice == "3":
            remove_item(inventory)

        elif choice == "4":
            print("Exiting program...")
            break

        else:
            print("Invalid choice. Try again.")


if __name__ == "__main__":
    main()
