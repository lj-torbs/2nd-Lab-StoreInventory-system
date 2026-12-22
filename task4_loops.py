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

import math
import re

def format_price(amount):
    return "P" + format(amount, ",.2f")

def whole_number(text):
    if re.fullmatch(r"[+-]?[0-9]+", text):
        return int(text)
    return None

def to_price(text):
    try:
        value = float(text)
    except ValueError:
        return None
    if not math.isfinite(value):
        return None
    return value

stock = {}

while True:
    try:
        line = input().strip()
    except EOFError:
        break
    if not line:
        continue
    parts = line.split()
    command = parts[0].upper()

    if command == "QUIT":
        print("Bye")
        break

    elif command == "ADD":
        if len(parts) < 5:
            print("Missing details")
            continue
        sku = parts[1].upper()
        qty = whole_number(parts[2])
        if qty is None or qty < 0:
            print("Invalid quantity")
            continue
        price = to_price(parts[3])
        if price is None or price <= 0:
            print("Invalid price")
            continue
        if sku in stock:
            print("SKU exists: " + sku)
            continue
        name = " ".join(parts[4:]).title()
        stock[sku] = {"name": name, "qty": qty, "price": price}
        print("Added: " + name + " (" + sku + ") x" + str(qty) + " at " + format_price(price))

    elif command == "SELL" or command == "RESTOCK":
        if len(parts) < 3:
            print("Missing details")
            continue
        sku = parts[1].upper()
        qty = whole_number(parts[2])
        if qty is None or qty <= 0:
            print("Invalid quantity")
            continue
        if sku not in stock:
            print("Unknown SKU: " + sku)
            continue
        item = stock[sku]
        if command == "SELL":
            if qty > item["qty"]:
                print("Not enough stock: only " + str(item["qty"]) + " left")
                continue
            item["qty"] -= qty
            print("Sold: " + str(qty) + " x " + item["name"] + ". Left: " + str(item["qty"]))
        else:
            item["qty"] += qty
            print("Restocked: " + item["name"] + " now " + str(item["qty"]))

    elif command == "REPORT":
        if not stock:
            print("No items")
            continue
        total = 0
        for sku in sorted(stock):
            item = stock[sku]
            print(sku + " | " + item["name"] + " | " + str(item["qty"]) + " | " + format_price(item["price"]))
            total += item["price"] * item["qty"]
        print("Total value: " + format_price(round(total, 2)))

    else:
        print("Unknown command: " + command)