

names = []
prices = []
quantities = []

while True:
    print("1. Add item")
    print("0. Exit")
    choice = input("Enter choice: ")

    if choice == "1":
        name = input("Enter item name: ")
        price = float(input("Enter price: "))
        quantity = int(input("Enter quantity: "))
        names.append(name)
        prices.append(price)
        quantities.append(quantity)
        print("Item added!")
    elif choice == "0":
        break
    else:
        print("Wrong choice")