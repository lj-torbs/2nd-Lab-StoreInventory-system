# Store Inventory System
# Feature 1: Add a new item (name, price, quantity)
# Feature 2: View all items
# Feature 3: Update the stock of an item

import math

items = {}  # item name in lowercase -> item record


def add_item(items, name, price, quantity):
    name = " ".join(name.split()).title()
    if name == "":
        return False, "Item name cannot be empty."
    if name.lower() in items:
        return False, name + " already exists."

    try:
        price = float(price)
    except ValueError:
        return False, "Price must be a number."
    if not math.isfinite(price) or price < 0:
        return False, "Price cannot be negative."

    if not quantity.strip().isdigit():
        return False, "Quantity must be a whole number, 0 or more."
    quantity = int(quantity)

    items[name.lower()] = {"name": name, "price": price, "quantity": quantity}
    return True, "Added item: " + name + " (price " + format(price, ".2f") + ", quantity " + str(quantity) + ")"


def list_items(items):
    # returns the lines to print, so the function does not print by itself
    if len(items) == 0:
        return ["No items yet."]
    lines = []
    for key in sorted(items):  # sorted() does not change the dictionary
        item = items[key]
        lines.append(
            item["name"] + " | Price: " + format(item["price"], ".2f")
            + " | Quantity: " + str(item["quantity"])
        )
    return lines


def update_stock(items, name, new_quantity):
    name = " ".join(name.split())
    if name == "":
        return False, "Item name cannot be empty."
    key = name.lower()
    if key not in items:
        return False, "No item named " + name.title() + "."
    if not new_quantity.strip().isdigit():
        return False, "Quantity must be a whole number, 0 or more."

    old_quantity = items[key]["quantity"]
    items[key]["quantity"] = int(new_quantity)
    return True, (
        "Updated " + items[key]["name"] + ": quantity "
        + str(old_quantity) + " -> " + str(items[key]["quantity"])
    )


def main():
    while True:
        print()
        print("=== Store Inventory System ===")
        print("1. Add a new item")
        print("2. View all items")
        print("3. Update the stock of an item")
        print("0. Exit")
        choice = input("Choose: ").strip()

        if choice == "1":
            name = input("Item name: ")
            price = input("Price: ")
            quantity = input("Quantity: ")
            ok, message = add_item(items, name, price, quantity)
            print(message)
        elif choice == "2":
            for line in list_items(items):
                print(line)
        elif choice == "3":
            name = input("Item name: ")
            new_quantity = input("New quantity: ")
            ok, message = update_stock(items, name, new_quantity)
            print(message)
        elif choice == "0":
            print("Goodbye")
            break
        else:
            print("Invalid choice.")


if __name__ == "__main__":
    main()