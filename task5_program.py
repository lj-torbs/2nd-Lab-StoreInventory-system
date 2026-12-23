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
    format_price= f"P{amount:,.2f}"  
    pass


def unit_price(base, qty, member=False):
    unit_price = base
    if qty >= 50:
        unit_price *= 0.80
    elif qty >= 10:
       unit_price *= 0.90

    if member:
        unit_price *= 0.95

    return round(unit_price, 2)
    pass


def shipping_fee(weight_kg, express=False):
   if weight_kg <= 1:
        shipping_fee = 80
   else:
        extra = weight_kg - 1
        extra_kg = int(extra) if extra == int(extra) else int(extra) + 1
        shipping_fee = 80 + extra_kg * 25

   if shipping_fee > 300:
        shipping_fee = 300

   if express:
        shipping_fee *= 2

   return shipping_fee
   pass


def make_sku(name, category, number):
   cat_part = category.strip()[:3].upper()
   name_part = "".join(word[0].upper() for word in name.split())
   num_part = f"{number:03d}"
   return f"{cat_part}-{name_part}-{num_part}"
   pass


def low_stock(items, threshold=5):
    filtered = [item for item in items if item["qty"] <= threshold]
    filtered.sort(key=lambda item: (item["qty"], item["name"]))
    return [item["name"] for item in filtered]
    pass


def by_category(items):
    result = {}
    for item in items:
        cat = item["category"]
        if cat not in result:
            result[cat] = []
        result[cat].append(item["name"])
    for cat in result:
        result[cat].sort()
    return result
    pass


def most_valuable(items, n=3):
    pairs = [(item["name"], round(item["price"] * item["qty"], 2)) for item in items]
    pairs.sort(key=lambda pair: (-pair[1], pair[0]))
    return pairs[:n]
    pass


def restock_plan(items, target=20):
    return {item["name"]: target - item["qty"] for item in items if item["qty"] < target}
    pass


def category_totals(items):
    category_totals = {}
    for item in items:
        cat = item["category"]
        category_totals[cat] = category_totals.get(cat, 0) + item["price"] * item["qty"]
    return {cat: round(total, 2) for cat, total in category_totals.items()}
    pass


def money(amount):
    return f"P{amount:,.2f}"

def whole_number(nums):
    try:
        n = int(nums)
        return n >= 0
    except ValueError:
        return False

def price_number(prinum):
    try:
        n = float(prinum)
        return n > 0
    except ValueError:
        return False

stock = {}  

while True:
    parts = input().split()

    if not parts:
        continue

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
        price = price_number(parts[3])
        name = " ".join(parts[4:]).title()



        if qty is None or qty < 0:
            print("Invalid quantity")
        elif price is None:
            print("Invalid price")
        elif sku in stock:
            print(f"SKU exists: {sku}")
        else:
            stock[sku] = {"name": name, "qty": qty, "price": price}
            print(f"Added: {name} ({sku}) x{qty} at {money(price)}")

    elif command in ("SELL", "RESTOCK"):
        if len(parts) < 3:
            print("Missing details")
            continue

        sku = parts[1].upper()
        qty = whole_number(parts[2])

        if qty is None or qty <= 0:
            print("Invalid quantity")
        elif sku not in stock:
            print(f"Unknown SKU: {sku}")
        else:
            item = stock[sku]
            if command == "RESTOCK":
                item["qty"] += qty
                print(f"Restocked: {item['name']} now {item['qty']}")
            elif qty > item["qty"]:
                print(f"Not enough stock: only {item['qty']} left")
            else:
                item["qty"] -= qty
                print(f"Sold: {qty} x {item['name']}. Left: {item['qty']}")

    elif command == "REPORT":
        if not stock:
            print("No items")
            continue

        total = 0
        for sku in sorted(stock):
            item = stock[sku]
            print(f"{sku} | {item['name']} | {item['qty']} | {money(item['price'])}")
            total += item["price"] * item["qty"]
        print(f"Total value: {money(total)}")

    else:
        print(f"Unknown command: {command}")
