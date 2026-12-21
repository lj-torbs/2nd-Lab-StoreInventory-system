
# Feature 2: View All Items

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


def view_items():
    print("\n=== INVENTORY ITEMS ===")
    print("SKU       ITEM NAME          QUANTITY    PRICE")
    print("-----------------------------------------------")

    for sku in sorted(inventory):
        item = inventory[sku]

        print(
            f"{sku:<10}"
            f"{item['name']:<20}"
            f"{item['qty']:<12}"
            f"P{item['price']:,.2f}"
        )


view_items()
