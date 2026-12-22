items = []

def add_item():
    name = input("Enter item name: ")
    price = float(input("Enter item price: "))
    quantity = int(input("Enter quantity: "))

    item = {
        "name": name,
        "price": price,
        "quantity": quantity
    }

    items.append(item)
    print(f"{name} added successfully!")


def view_items():
    if not items:
        print("No items")
    else:
        for item in items:
            print(f"Name: {item['name']}")
            print(f"Price: {item['price']}")
            print(f"Quantity: {item['quantity']}")
            print("-------------------")

def search_item():
    search_name = input("Enter item name to search: ")

    for item in items:
        if item["name"].lower() == search_name.lower():
            print(f"Name: {item['name']}")
            print(f"Price: {item['price']}")
            print(f"Quantity: {item['quantity']}")
            return

    print("Not found")


while True:
    choice = input("1-Add  2-View  3-Search  0-Exit: ")

    if choice == "1":
        add_item()
    elif choice == "2":
        view_items()
    elif choice == "3":
        search_item()
    elif choice == "0":
        print("Exiting program...")
        break