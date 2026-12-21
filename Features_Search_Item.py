def search_item(stock, sku):
    sku=sku.strip().upper()

    if sku in stock:
        item = stock[sku]

        print("\nItem Found!")
        print("SKU:", sku)
        print("Name:", item["name"])
        print("Quantity:", item["qty"])
        print("Price: P{:,.2f}".format(item["price"]))

    else:
        print("Unknown SKU:", sku)

if __name__ == "__main__":
    stock = {
        "BK-001": {
            "name": "Python Book",
            "qty": 12,
            "price": 450.00
        },

        "El-002": {
            "name": "Wireless Mouse",
            "qty": 5,
            "price": 450.00
        }
    }

    sku = input("Enter SKU to search: ")
    search_item(stock, sku)