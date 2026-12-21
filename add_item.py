
# Feature 1: Add a New Item

inventory = {}


def add_item():
    print("\n=== ADD NEW ITEM ===")

    sku = input("Enter SKU: ").strip().upper()

    if sku in inventory:
        print("Item already exists!")
        return

    name = input("Enter item name: ").strip()
    qty = int(input("Enter quantity: "))
    price = float(input("Enter price: "))

    inventory[sku] = {
        "name": name,
        "qty": qty,
        "price": price
    }

    print("Item added successfully!")


# Main program
add_item()

print("\n=== INVENTORY ===")

for sku, item in inventory.items():
    print(f"{sku} - {item['name']} | Qty: {item['qty']} | Price: P{item['price']:.2f}")
