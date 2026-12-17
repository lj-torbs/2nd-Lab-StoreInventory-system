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

def unit_price(price, qty):
    if qty >= 50:
        discounted = price * 0.80
    elif qty >= 50:
        discounted = price * 0.90
    else:
        discounted = price
    return round(discounted, 2)

k = int(input())
stock = {}

for _ in range(k):
    line = input().strip()
    sku, name, qty_str, price_str = line.split(",")
    sku_key = sku.strip().upper()
    stock[sku_key] = {
        "sku": sku_key,
        "name": name.strip(),
        "qty": int(qty_str.strip()),
        "price": float(price_str.strip()),
    }

m = int (input())
accepted_count = 0
rejected_count = 0
total_revenue = 0.0

for _ in range(m):
    order_line = input().strip()
    order_sku, order_qty_str = order_line.split(",")
    sku_key = order_sku.strip().upper()
    order_qty = int(order_qty_str.strip())

    if sku_key not in stock:
        print(f"REJECTED {sku_key}: unknown SKU")
        rejected_count += 1
    elif order_qty > stock[sku_key]["qty"]:
        available =  stock[sku_key]["qty"]
        print(f"REJECTED {sku_key}: only {available} left")
        rejected_count += 1

    else:
        item = stock[sku_key]
        final_unit_price = unit_price(item["price"], order_qty)
        line_amount = round(final_unit_price * order_qty, 2)

        item["qty"] -= order_qty
        total_revenue += line_amount
        accepted_count += 1

        print(
            f"OK {sku_key} {item['name']} x{order_qty} = {format_price(line_amount)}"
        )

        print("---")
        print(f"Accepted: {accepted_count} Rejected: {rejected_count}")
        print(f"Revenue: {format_price(total_revenue)}")
        print(f"Remaining stock:")

        for sku_key in sorted(stock.keys()):
            item = stock[sku_key]
            print(f"{sku_key} {item['name']}: {item['qty']}")

            

