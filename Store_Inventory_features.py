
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


if __name__ == "__main__":
    inventory = []
    add_item(inventory)
    print(inventory)
