# Task 4: The stock console (25 points)
#
# Write a program that keeps asking for commands (one per line, using input()) until the command is QUIT.
# It keeps a small stock list. The command word and SKU can be typed in any capitalisation, with extra
# spaces. SKUs are always stored and printed in capitals ("ec-002" becomes "EC-002").
#
# Money is shown like P1,250.50 (a P, thousands commas, 2 decimals).
#
#   ADD <sku> <qty> <price> <item name>
#       The name can have several words; store and print it in Title Case.
#       Check in this order:
#         fewer than 5 parts             -> Missing details
#         qty is not a whole number, or below 0   -> Invalid quantity     (so "x", "2.5" and "-3" are invalid)
#         price is not a number, or 0 or below    -> Invalid price
#         the SKU is already in stock             -> SKU exists: EC-002
#         otherwise add it                        -> Added: Wireless Mouse (EC-002) x5 at P199.50
#
#   SELL <sku> <qty>
#       Check in this order:
#         fewer than 3 parts                       -> Missing details
#         qty is not a whole number, or 0 or below -> Invalid quantity
#         SKU not in stock                         -> Unknown SKU: ZZ9
#         qty is more than what is in stock        -> Not enough stock: only 6 left
#         otherwise reduce the stock               -> Sold: 4 x Pen. Left: 6
#
#   RESTOCK <sku> <qty>
#       Same checks as SELL, except there is no "not enough stock" case. On success:
#                                                   Restocked: Pen now 12
#
#   REPORT
#       No items yet -> print   No items
#       Otherwise one line per item, sorted by SKU:
#           BK-001 | Python Book | 3 | P450.00
#       then a last line with the stock value of everything (price x qty, added up):
#           Total value: P2,347.50
#
#   QUIT
#       Print   Bye   and stop. Nothing after QUIT is read.
#
# Other rules:
#   - A blank line is ignored (print nothing).
#   - Any other command word: print   Unknown command: HELLO     (the word in capitals)
#
# RULE: never put text inside input(). The tests type the commands for you and compare your printed lines.

# TODO: write your program below
def format_price(amount):
    return "P{:,.2f}".format(amount)


items = {}

while True:
    command = input().strip()

    if command == "":
        continue

    parts = command.split()
    action = parts[0].upper()

    if action == "QUIT":
        print("Bye")
        break

    elif action == "ADD":
        if len(parts) < 5:
            print("Missing details")
            continue

        sku = parts[1].upper()

        try:
            qty = int(parts[2])
        except ValueError:
            print("Invalid quantity")
            continue

        if qty < 0:
            print("Invalid quantity")
            continue

        try:
            price = float(parts[3])
        except ValueError:
            print("Invalid price")
            continue

        if price <= 0:
            print("Invalid price")
            continue

        if sku in items:
            print("SKU exists:", sku)
            continue

        name = " ".join(parts[4:]).title()
        items[sku] = {
            "name": name,
            "qty": qty,
            "price": price
        }

        print(
            "Added:", name, "(" + sku + ")",
            "x" + str(qty),
            "at", format_price(price)
        )

    elif action == "SELL":
        if len(parts) < 3:
            print("Missing details")
            continue

        sku = parts[1].upper()

        try:
            qty = int(parts[2])
        except ValueError:
            print("Invalid quantity")
            continue

        if qty <= 0:
            print("Invalid quantity")
            continue

        if sku not in items:
            print("Unknown SKU:", sku)
            continue

        if qty > items[sku]["qty"]:
            print("Not enough stock: only", items[sku]["qty"], "left")
            continue

        items[sku]["qty"] -= qty
        print("Sold:", qty, "x", items[sku]["name"] + ".", "Left:", items[sku]["qty"])

    elif action == "RESTOCK":
        if len(parts) < 3:
            print("Missing details")
            continue

        sku = parts[1].upper()

        try:
            qty = int(parts[2])
        except ValueError:
            print("Invalid quantity")
            continue

        if qty <= 0:
            print("Invalid quantity")
            continue

        if sku not in items:
            print("Unknown SKU:", sku)
            continue

        items[sku]["qty"] += qty
        print("Restocked:", items[sku]["name"], "now", items[sku]["qty"])

    elif action == "REPORT":
        if len(items) == 0:
            print("No items")
            continue

        total_value = 0

        for sku in sorted(items):
            item = items[sku]
            stock_value = item["price"] * item["qty"]
            total_value += stock_value

            print(
                sku + " |",
                item["name"] + " |",
                item["qty"], "|",
                format_price(item["price"])
            )

        print("Total value:", format_price(total_value))

    # FEATURE 1: UPDATE STOCK
    # Usage: UPDATE <sku> <new_quantity>
    # Replaces the current quantity with the new quantity.
    elif action == "UPDATE":
        if len(parts) < 3:
            print("Missing details")
            continue

        sku = parts[1].upper()

        try:
            new_qty = int(parts[2])
        except ValueError:
            print("Invalid quantity")
            continue

        if new_qty < 0:
            print("Invalid quantity")
            continue

        if sku not in items:
            print("Unknown SKU:", sku)
            continue

        items[sku]["qty"] = new_qty
        print("Updated:", items[sku]["name"], "stock to", new_qty)

    # FEATURE 2: REMOVE ITEM
    # Usage: REMOVE <sku>
    # Deletes the item from the inventory.
    elif action == "REMOVE":
        if len(parts) < 2:
            print("Missing details")
            continue

        sku = parts[1].upper()

        if sku not in items:
            print("Unknown SKU:", sku)
            continue

        removed_name = items[sku]["name"]
        del items[sku]
        print("Removed:", removed_name, "(" + sku + ")")

    else:
        print("Unknown command:", action)
