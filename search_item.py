
# Feature 3: Search for an Item

inventory = {
    "BK-001": {
        "name": "Python Book",
        "qty": 12,
        "price": 450.00
    },
    "BK-002": {
        "name": "Java Book",
        "qty": 8,
        "price": 350.00
    },
    "BK-003": {
        "name": "Database Book",
        "qty": 15,
        "price": 400.00
    }
}


def search_item():
    print("\n=== SEARCH ITEM ===")

    sku = input("Enter SKU to search: ").strip().upper()

    if sku in inventory:
        item = inventory[sku]

        print("\nItem Found!")
        print(f"SKU: {sku}")
        print(f"Item Name: {item['name']}")
        print(f"Quantity: {item['qty']}")
        print(f"Price: P{item['price']:,.2f}")

    else:
        print(f"\nItem with SKU {sku} not found.")


search_item()
