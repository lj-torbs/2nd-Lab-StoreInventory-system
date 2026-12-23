
def view_items(inventory):
    if not inventory:
        print("No items in inventory.")
        return

    print(f"{'Item Name':<20}{'Price':>10}{'Quantity':>10}")
    print("-" * 40)

    for item in inventory:
        print(
            f"{item['name']:<20}"
            f"{item['price']:>10.2f}"
            f"{item['quantity']:>10}"
        )


def update_stock(inventory):
    if not inventory:
        print("No items available to update.")
        return

    name = input("Pick item to update: ").strip().lower()

    for item in inventory:
        if item["name"].lower() == name:
            try:
                new_qty = int(
                    input(f"New quantity (current {item['quantity']}): ")
                )
            except ValueError:
                print("Quantity must be a whole number.")
                return

            if new_qty < 0:
                print("Quantity cannot be negative.")
                return

            item["quantity"] = new_qty

            print(f"{item['name']} now has {new_qty} in stock.")
            return

    print("Item not found.")
