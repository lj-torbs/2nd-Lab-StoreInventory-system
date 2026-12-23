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

# Formats a number as Philippine Peso with commas and 2 decimal places
def format_price(amount):
    return "P{:,.2f}".format(amount)


# Creates an empty dictionary to store all inventory items
# Each SKU will be used as the key
items = {}


# Keeps the program running until the user enters QUIT
while True:

    # Gets a command from the user and removes extra spaces
    command = input().strip()

    # Skips empty input and returns to the beginning of the loop
    if command == "":
        continue

    # Splits the command into separate parts
    parts = command.split()

    # Gets the first part as the action and converts it to uppercase
    action = parts[0].upper()


    # QUIT COMMAND: Ends the program
    if action == "QUIT":
        print("Bye")
        break


    # ADD COMMAND: Adds a new item to the inventory
    elif action == "ADD":

        # Checks if all required details are provided
        if len(parts) < 5:
            print("Missing details")
            continue

        # Gets the SKU and converts it to uppercase
        sku = parts[1].upper()

        # Converts the quantity into an integer
        try:
            qty = int(parts[2])
        except ValueError:
            print("Invalid quantity")
            continue

        # Quantity cannot be negative
        if qty < 0:
            print("Invalid quantity")
            continue

        # Converts the price into a decimal number
        try:
            price = float(parts[3])
        except ValueError:
            print("Invalid price")
            continue

        # Price must be greater than zero
        if price <= 0:
            print("Invalid price")
            continue

        # Prevents adding an item with an SKU that already exists
        if sku in items:
            print("SKU exists:", sku)
            continue

        # Combines the remaining parts into the item name
        # title() capitalizes the first letter of each word
        name = " ".join(parts[4:]).title()

        # Saves the new item in the dictionary
        items[sku] = {
            "name": name,
            "qty": qty,
            "price": price
        }

        # Displays the details of the newly added item
        print(
            "Added:", name, "(" + sku + ")",
            "x" + str(qty),
            "at", format_price(price)
        )


    # SELL COMMAND: Removes a quantity from the inventory
    elif action == "SELL":

        # Checks if the SKU and quantity are provided
        if len(parts) < 3:
            print("Missing details")
            continue

        # Gets the SKU and converts it to uppercase
        sku = parts[1].upper()

        # Converts the selling quantity into an integer
        try:
            qty = int(parts[2])
        except ValueError:
            print("Invalid quantity")
            continue

        # Selling quantity must be greater than zero
        if qty <= 0:
            print("Invalid quantity")
            continue

        # Checks if the SKU exists in the inventory
        if sku not in items:
            print("Unknown SKU:", sku)
            continue

        # Checks if there is enough stock for the sale
        if qty > items[sku]["qty"]:
            print("Not enough stock: only", items[sku]["qty"], "left")
            continue

        # Subtracts the sold quantity from the available stock
        items[sku]["qty"] -= qty

        # Displays the sold quantity and remaining stock
        print("Sold:", qty, "x", items[sku]["name"] + ".", "Left:", items[sku]["qty"])


    # RESTOCK COMMAND: Adds more quantity to an existing item
    elif action == "RESTOCK":

        # Checks if the SKU and quantity are provided
        if len(parts) < 3:
            print("Missing details")
            continue

        # Gets the SKU and converts it to uppercase
        sku = parts[1].upper()

        # Converts the restock quantity into an integer
        try:
            qty = int(parts[2])
        except ValueError:
            print("Invalid quantity")
            continue

        # Restock quantity must be greater than zero
        if qty <= 0:
            print("Invalid quantity")
            continue

        # Checks if the SKU exists in the inventory
        if sku not in items:
            print("Unknown SKU:", sku)
            continue

        # Adds the new quantity to the existing stock
        items[sku]["qty"] += qty

        # Displays the updated stock quantity
        print(
            "Restocked:",
            items[sku]["name"],
            "now", items[sku]["qty"]
        )


    # REPORT COMMAND: Displays all inventory items and their total value
    elif action == "REPORT":

        # Checks if the inventory is empty
        if len(items) == 0:
            print("No items")
            continue

        # Initializes the total inventory value
        total_value = 0

        # Sorts the SKUs alphabetically before displaying the items
        for sku in sorted(items):

            # Gets the details of the current item
            item = items[sku]

            # Calculates the total value of this item's stock
            # Formula: price multiplied by quantity
            stock_value = item["price"] * item["qty"]

            # Adds the item's stock value to the overall total
            total_value += stock_value

            # Displays the item's SKU, name, quantity, and unit price
            print(
                sku + " |",
                item["name"] + " |",
                item["qty"], "|",
                format_price(item["price"])
            )

        # Displays the total value of all inventory items
        print("Total value:", format_price(total_value))


    # Handles commands that are not recognized
    else:
        print("Unknown command:", action)