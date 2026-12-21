inventory = []

def add_item():
    name = input("Enter item name: ").strip()
    price = float(input("Enter item price: "))
    qty = int(input("Enter item quantity: "))
    inventory.append({"name": name, "price": price, "qty": qty})
    print(f"Added {name} (x{qty}) at P{price:,.2f}!\n")

def main():
    while True:
        print("=== Store Inventory Menu ===")
        print("1. Add a new item")
        print("0. Exit")
        choice = input("Choose an option: ").strip()

        if choice == "1":
            add_item()
        elif choice == "0":
            print("Goodbye!")
            break
        else:
            print("Invalid choice. Try again.\n")

if __name__ == "__main__":
    main()
