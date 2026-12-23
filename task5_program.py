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
    if qty >= 50:
        price = base * 0.80
    elif qty >= 10:
        price = base * 0.90
    else:
        price = base
    return round(price, 2)


def read_stock():
    stock = {}
    for _ in range(int(input())):
        sku, name, qty, price = input().split(",")
        stock[sku.strip().upper()] = {
            "name": name.strip(),
            "qty": int(qty),
            "price": float(price),
        }
    return stock


def process_orders(stock):
    accepted = 0
    rejected = 0
    revenue = 0

    for _ in range(int(input())):
        sku, qty = input().split(",")
        sku = sku.strip().upper()
        qty = int(qty)

        if sku not in stock:
            print(f"REJECTED {sku}: unknown SKU")
            rejected += 1
            continue

        item = stock[sku]
        if qty > item["qty"]:
            print(f"REJECTED {sku}: only {item['qty']} left")
            rejected += 1
            continue

        amount = round(unit_price(item["price"], qty) * qty, 2)
        item["qty"] -= qty
        accepted += 1
        revenue += amount
        print(f"OK {sku} {item['name']} x{qty} = {format_price(amount)}")

    return accepted, rejected, revenue


def main():
    stock = read_stock()
    accepted, rejected, revenue = process_orders(stock)

    print("---")
    print(f"Accepted: {accepted} Rejected: {rejected}")
    print(f"Revenue: {format_price(revenue)}")
    print("Remaining stock:")
    for sku in sorted(stock):
        print(f"{sku} {stock[sku]['name']}: {stock[sku]['qty']}")


if __name__ == "__main__":
    main()