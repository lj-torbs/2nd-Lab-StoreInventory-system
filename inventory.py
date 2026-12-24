

names = []
prices = []
quantities = []

while True:
    print("1. Add item")
    print("2. View items")
    print("3. Update item")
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
    elif choice == "3":
        name = input("Enter item name to update: ")
        found = False
        for i in range(len(names)):
            if names[i] == name:
                quantities[i] = int(input("Enter new quantity: "))
                found = True
                if found == False:
                    print("Item not found")
    elif choice == "0":
        break
    else:
        print("Wrong choice")