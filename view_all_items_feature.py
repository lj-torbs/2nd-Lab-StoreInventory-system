inventory = {
    "BK-001": {
        "name": "Python Book",
        "qty": 23,
        "price": 370.00
    },
    "BK-002": {
        "name": "Java Book",
        "qty": 14,
        "price": 430.00
    },
    "BK-003": {
        "name": "Database Book",
        "qty": 17,
        "price": 410.00
    }
}


def item_viewer():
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

item_viewer()