# Task 3: Lists and dictionaries (15 points)
#
# An item is a dictionary like this:
#     {"sku": "BK-001", "name": "Python Book", "qty": 12, "price": 450.0, "category": "Books"}
# The stock value of an item is price x qty, rounded to 2 decimals.
#
# Write the five functions below. Keep the names and parameters. RETURN the answer, do not print.
# Do NOT change the list or dictionaries that are passed in (copy first if you need to sort).
# Do not call input() in this file.
#
# 1. low_stock(items, threshold=5)
#      Names of items with qty at or below the threshold, fewest first. If qty is equal, sort the names A to Z.
#
# 2. by_category(items)
#      Dictionary: category -> list of item names (A to Z).
#
# 3. most_valuable(items, n=3)
#      The n items with the highest stock value, as a list of (name, stock value) tuples, highest first.
#      If two values are equal, the name that comes first A to Z goes first. If there are fewer than n items, return them all.
#
# 4. restock_plan(items, target=20)
#      Dictionary: name -> how many units to order to reach the target, only for items with qty BELOW the target.
#
# 5. category_totals(items)
#      Dictionary: category -> total stock value of that category, rounded to 2 decimals.


def _value(item):
    return round(item["price"] * item["qty"], 2)

def low_stock(items, threshold=5):
    chosen = [i for i in items if i["qty"] <= threshold]
    chosen.sort(key=lambda i: (i["qty"], i["name"]))
    return [i["name"] for i in chosen]

def by_category(items):
    groups = {}
    for item in items:
        groups.setdefault(item["category"], []).append(item["name"])
    for category in groups:
        groups[category].sort()
    return groups

def most_valuable(items, n=3):
    pairs = [(i["name"], _value(i)) for i in items]
    pairs.sort(key=lambda p: (-p[1], p[0]))
    return pairs[:n]

def restock_plan(items, target=20):
    return {i["name"]: target - i["qty"] for i in items if i["qty"] < target}

def category_totals(items):
    totals = {}
    for item in items:
        totals[item["category"]] = totals.get(item["category"], 0) + _value(item)
    return {category: round(total, 2) for category, total in totals.items()}