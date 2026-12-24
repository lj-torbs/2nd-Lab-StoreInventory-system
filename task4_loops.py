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

stock = {}

while True:
    line = input()
    parts = line.split()

    if len(parts) == 0:
        continue

    cmd = parts[0].upper()

    if cmd == "QUIT":
        print("Bye")
        break

    elif cmd == "ADD":
        if len(parts) < 5:
            print("Missing details")
        elif not parts[2].isdigit():
            print("Invalid quantity")
        else:
            sku = parts[1].upper()
            qty = int(parts[2])
            try:
                price = float(parts[3])
            except:
                price = 0
            if price <= 0:
                print("Invalid price")
            elif sku in stock:
                print("SKU exists: " + sku)
            else:
                name = " ".join(parts[4:]).title()
                stock[sku] = [name, qty, price]
                print("Added: " + name + " (" + sku + ") x" + str(qty) + " at P" + format(price, ",.2f"))

    elif cmd == "SELL":
        if len(parts) < 3:
            print("Missing details")
        elif not parts[2].isdigit() or int(parts[2]) <= 0:
            print("Invalid quantity")
        else:
            sku = parts[1].upper()
            qty = int(parts[2])
            if sku not in stock:
                print("Unknown SKU: " + sku)
            elif qty > stock[sku][1]:
                print("Not enough stock: only " + str(stock[sku][1]) + " left")
            else:
                stock[sku][1] = stock[sku][1] - qty
                print("Sold: " + str(qty) + " x " + stock[sku][0] + ". Left: " + str(stock[sku][1]))

    elif cmd == "RESTOCK":
        if len(parts) < 3:
            print("Missing details")
        elif not parts[2].isdigit() or int(parts[2]) <= 0:
            print("Invalid quantity")
        else:
            sku = parts[1].upper()
            qty = int(parts[2])
            if sku not in stock:
                print("Unknown SKU: " + sku)
            else:
                stock[sku][1] = stock[sku][1] + qty
                print("Restocked: " + stock[sku][0] + " now " + str(stock[sku][1]))

    elif cmd == "REPORT":
        if len(stock) == 0:
            print("No items")
        else:
            total = 0
            for sku in sorted(stock):
                item = stock[sku]
                print(sku + " | " + item[0] + " | " + str(item[1]) + " | P" + format(item[2], ",.2f"))
                total = total + item[2] * item[1]
            print("Total value: P" + format(total, ",.2f"))

    else:
        print("Unknown command: " + cmd)
