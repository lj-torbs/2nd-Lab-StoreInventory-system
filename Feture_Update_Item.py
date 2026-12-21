def update_item(stock, sku, name, price, qty):
    sku=sku.strip().upper()

    if sku not in stock:
        print("Unknwon SKU:", sku)
        return

    if name.strip() == "":
        print("Invalid item name")
        return

    if price <= 0:
        print("Invalid price")
        return

    if qty < 0:
        print("Invalid quantity")
        return

    stock[sku]["name"] = name.strip().title()
    stock[sku]["price"] = price
    stock[sku]["qty"] = qty

    print("Item successfully updated!")
    print("SKU:", sku)
    print("Name:", stock[sku]["name"])
    print("Price: P{:,.2f}".format(price))
    print("Quantity:", qty)

if __name__ == "__main__":

    stock = {
        "BK-001": {
            "name": "Python Book",
            "qty": 12,
            "price" : 450.00
        }
    }

    sku = input("Enter SKU: ")
    name = input("Enter new item name: ")

    try:
        price = float(input("Enter new price: "))
        qty = int(input("ENter new quantity: "))

        update_item(stock, sku, name, price, qty)

    except ValueError:
        print("Invalid input")
