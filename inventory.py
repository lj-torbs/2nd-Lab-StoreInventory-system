

names = []
prices = []
quantities = []

while True:
    print("1. Add item")
    print("2. View items")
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
    elif choice == "2":
        for i in range(len(names)):
            print(names[i], prices[i], quantities[i])
    elif choice == "0":
        break
    else:
        print("Wrong choice")