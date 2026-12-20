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


def format_price(value):
    return "P{:,.2f}".format(value)


def discount_rate(qty):
    if qty >= 50:
        return 0.20
    if qty >= 10:
        return 0.10
    return 0.0


def unit_price(price, qty):
    return price * (1 - discount_rate(qty))


def main():
    k = int(input().strip())
    stock = {}  # sku -> [name, qty, price]
    for _ in range(k):
        parts = input().strip().split(",")
        sku = parts[0].strip().upper()
        name = parts[1].strip()
        qty = int(parts[2].strip())
        price = float(parts[3].strip())
        stock[sku] = [name, qty, price]

    m = int(input().strip())
    accepted = 0
    rejected = 0
    revenue = 0.0

    for _ in range(m):
        parts = input().strip().split(",")
        sku = parts[0].strip().upper()
        qty = int(parts[1].strip())

        if sku not in stock:
            print("REJECTED {}: unknown SKU".format(sku))
            rejected += 1
            continue
        item = stock[sku]
        if qty > item[1]:
            print("REJECTED {}: only {} left".format(sku, item[1]))
            rejected += 1
            continue

        item[1] -= qty
        amount = round(unit_price(item[2], qty) * qty, 2)
        revenue += amount
        accepted += 1
        print("OK {} {} x{} = {}".format(sku, item[0], qty, format_price(amount)))

    print("---")
    print("Accepted: {} Rejected: {}".format(accepted, rejected))
    print("Revenue: " + format_price(revenue))
    print("Remaining stock:")
    for sku in sorted(stock):
        name, qty, price = stock[sku]
        print("{} {}: {}".format(sku, name, qty))


main()