def search_item():
    query = input("Enter item name to search: ").strip().lower()
    found = False
    for name, info in inventory.items():
        if query in name.lower():
            print(f"Found: {name} - P{info['price']:.2f} (Stock: {info['qty']})")
            found = True
    if not found:
        print("No matching item found.")