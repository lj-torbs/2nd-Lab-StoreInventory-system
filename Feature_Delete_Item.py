def delete_item(stock, sku):
    sku = sku.strip().upper()

    if sku in stock:
        name = stock[sku]["name"]

        del stock[sku]

        print("Item successfully deleted!")
        print("Deleted:", name)
        print("SKU:", sku)

    else:
        print("Unknwon SKU:", sku)

if __name__ == "__main__":
    stock = {
        "BK-001":{
            "name": "Python Book",
            "qty": 12,
            "price": 450.00
        } ,
        "EL-002": {
            "name": "Wireless Mouse",
            "qty": 5,
            "price": 199.50
        }
    }

    sku = input("Enter SKU to delete: ")
    delete_item(stock, sku)