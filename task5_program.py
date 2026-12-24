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

def format_price(amount):
    return f"P{amount:,.2f}"


def unit_price(base, qty, member=False):
    if qty >= 50:
        price = base * 0.80
    elif qty >= 10:
        price = base * 0.90
    else:
        price = float(base)

    if member:
        price *= 0.95

    return round(price, 2)


def main():
    first_line = input().strip()
    if not first_line:
        return

    k = int(first_line)
    stock = {}

    for _ in range(k):
        line = input().strip()
        if not line:
            continue
        sku_raw, name_raw, qty_raw, price_raw = line.split(",", 3)
        sku = sku_raw.strip().upper()
        name = " ".join(name_raw.strip().split())
        qty = int(qty_raw.strip())
        price = float(price_raw.strip())

        stock[sku] = {
            "name": name,
            "qty": qty,
            "price": price,
        }

    m_line = input().strip()
    m = int(m_line) if m_line else 0

    accepted = 0
    rejected = 0
    revenue = 0.0

    for _ in range(m):
        line = input().strip()
        if not line:
            continue
        sku_raw, qty_raw = line.split(",", 1)
        sku = sku_raw.strip().upper()
        qty = int(qty_raw.strip())

        if sku not in stock:
            print(f"REJECTED {sku}: unknown SKU")
            rejected += 1
            continue

        item = stock[sku]
        if qty > item["qty"]:
            print(f"REJECTED {sku}: only {item['qty']} left")
            rejected += 1
            continue

        item["qty"] -= qty
        line_total = round(unit_price(item["price"], qty, member=False) * qty, 2)
        revenue += line_total
        accepted += 1
        print(f"OK {sku} {item['name']} x{qty} = {format_price(line_total)}")

    print("---")
    print(f"Accepted: {accepted} Rejected: {rejected}")
    print(f"Revenue: {format_price(revenue)}")
    print("Remaining stock:")
    for sku in sorted(stock.keys()):
        item = stock[sku]
        print(f"{sku} {item['name']}: {item['qty']}")


if __name__ == "__main__":
    main()

