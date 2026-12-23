# Task 5: Order processor (15 points)
#
# Combine your work from Tasks 2 to 4 into one program. Copy and paste the functions you need from
# your own earlier files (format_price and the discount part of unit_price are a good start).
#
# Input (use input()):
#     line 1:          K, the number of stock items
#     next K lines:    sku,name,qty,price          for example   BK-001,Python Book,12,450.00
#     next line:       M, the number of orders
#     next M lines:    sku,qty                     for example   bk-001,2
# Names have no commas. SKUs in orders can be in any capitalisation.
#
# Process the orders in order. Stock goes down after every accepted order, so a later order can fail.
# For every order print ONE line:
#     accepted:                       OK BK-001 Python Book x2 = P900.00
#         The line amount is unit_price(price, qty) x qty, rounded to 2 decimals, using the discount tiers
#         from Task 2 (50 or more: 20% off, 10 to 49: 10% off, no member discount here).
#     SKU not in stock list:          REJECTED XX-999: unknown SKU
#     qty more than what is left:     REJECTED EL-002: only 2 left
#
# After the orders print:
#     ---
#     Accepted: 3 Rejected: 1
#     Revenue: P2,212.50
#     Remaining stock:
#     BK-001 Python Book: 10          (one line per item, sorted by SKU, including items at 0)
#
# RULE: never put text inside input(). The tests type the answers for you and compare your printed lines.

# TODO: write your program below

def format_price(amount):
    return f"P{amount:,.2f}"


def unit_price(base, qty):
    price = base
    if qty >= 50:
        price *= 0.80
    elif qty >= 10:
        price *= 0.90
    return round(price, 2)


def main():
    # Read stock items
    k = int(input().strip())
    inventory = {}

    for _ in range(k):
        line = input().strip()
        sku, name, qty, price = line.split(",")
        sku = sku.strip().upper()
        inventory[sku] = {
            "name": name.strip(),
            "qty": int(qty.strip()),
            "price": float(price.strip()),
        }

    # Read and process orders
    m = int(input().strip())
    accepted = 0
    rejected = 0
    revenue = 0.0

    for _ in range(m):
        line = input().strip()
        raw_sku, raw_qty = line.split(",")
        sku = raw_sku.strip().upper()
        qty = int(raw_qty.strip())

        if sku not in inventory:
            print(f"REJECTED {sku}: unknown SKU")
            rejected += 1
        elif qty > inventory[sku]["qty"]:
            print(f"REJECTED {sku}: only {inventory[sku]['qty']} left")
            rejected += 1
        else:
            item = inventory[sku]
            item["qty"] -= qty
            line_amount = round(unit_price(item["price"], qty) * qty, 2)
            revenue = round(revenue + line_amount, 2)
            accepted += 1
            print(f"OK {sku} {item['name']} x{qty} = {format_price(line_amount)}")

    # Print summary
    print("---")
    print(f"Accepted: {accepted} Rejected: {rejected}")
    print(f"Revenue: {format_price(revenue)}")
    print("Remaining stock:")
    for sku in sorted(inventory.keys()):
        item = inventory[sku]
        print(f"{sku} {item['name']}: {item['qty']}")


if __name__ == "__main__":
    main()