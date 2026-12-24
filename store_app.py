#feature 1
inventory = {
    "Notebook": {"price": 40.00, "qty": 12},
    "Ballpen": {"price": 13.00, "qty": 3},
    "Notebook": {"price": 10.00, "qty": 20},
    "Notebook": {"price": 35.00, "qty": 4},
}

def view_all_items():
    print("\n----- ALL Store Items -----")
    for name, info in inventory.items():
        print(f"{name} - P{info['price']:.2f} (stock: {info['qty']})")
        
def main():
    while True:
        print("\n1. View all items")
        print("0. Exit")
        choice = input("Choose an option: ").strip()
        if choice == "1":
            view_all_items()
        elif choice == "0":
            print("Goodbye")
            break
        else:
            print("Invalid")
            
#feature 2
def search_item():
    query = input("Enter item name to search: ").strip().lower()
    found = False
    for name, info in inventory.items():
        if query in name.lower():
            print(f"Found: {name} - P{info['price']:.2f} (Stock: {info['qty']})")
            found = True
    if not found:
        print("No matching item found.")
        
#feature 3
def show_low_stock(threshold=5):
    print(f"\n--- Low Stock Items (<= {threshold}) ---")
    any_low = False
    for name, info in inventory.items():
        if info["qty"] <= threshold:
            print(f"{name} - Only {info['qty']} left (P{info['price']:.2f})")
            any_low = True
    if not any_low:
        print("All items have sufficient stock.")                    