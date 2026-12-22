inventory = []


def add_item():
  name = input("Enter item name: ").strip()
  if not name:
    print("Item name cannot be empty.")
    return

  try:
    price = float(input("Enter item price: "))
    quantity = int(input("Enter item quantity: "))
  except ValueError:
    print(
        "Invalid input. Price must be a number and quantity must be a whole"
        " number."
    )
    return

  if price < 0 or quantity < 0:
    print("Price and quantity cannot be negative.")
    return

  item = {
      "name": name,
      "price": price,
      "quantity": quantity,
  }
  inventory.append(item)
  print(f"Added '{name}' (P{price:,.2f} x {quantity}) to inventory.")


def view_items():
  if not inventory:
    print("Inventory is empty.")
    return

  print("\n--- Current Inventory ---")
  total_value = 0.0
  for i, item in enumerate(inventory, start=1):
    item_total = item["price"] * item["quantity"]
    total_value += item_total
    print(
        f"{i}. {item['name']} - P{item['price']:,.2f} x {item['quantity']} ="
        f" P{item_total:,.2f}"
    )
  print(f"Total Inventory Value: P{total_value:,.2f}")


def search_item():
  if not inventory:
    print("Inventory is empty.")
    return

  query = input("Enter item name to search: ").strip().lower()
  if not query:
    print("Search query cannot be empty.")
    return

  matches = [item for item in inventory if query in item["name"].lower()]
  if not matches:
    print(f"No items found matching '{query}'.")
    return

  print(f"\n--- Search Results for '{query}' ---")
  for i, item in enumerate(matches, start=1):
    item_total = item["price"] * item["quantity"]
    print(
        f"{i}. {item['name']} - P{item['price']:,.2f} x {item['quantity']} ="
        f" P{item_total:,.2f}"
    )


def main():
  while True:
    print("\n=== Store Inventory System ===")
    print("1. Add a new item")
    print("2. View all items")
    print("3. Search item")
    print("0. Exit")

    choice = input("Choose an option: ").strip()

    if choice == "1":
      add_item()
    elif choice == "2":
      view_items()
    elif choice == "3":
      search_item()
    elif choice == "0":
      print("Goodbye!")
      break
    else:
      print("Invalid option. Please try again.")


if __name__ == "__main__":
  main()