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


def low_stock(items, threshold=5):
    filtered = [item for item in items if item["qty"] <= threshold]
    filtered.sort(key=lambda item: (item["qty"], item["name"]))
    return [item["name"] for item in filtered]


def by_category(items):
    grouped = {}
    for item in items:
        category = item["category"]
        grouped.setdefault(category, []).append(item["name"])
    for category in grouped:
        grouped[category] = sorted(grouped[category])
    return grouped


def most_valuable(items, n=3):
    if n <= 0:
        return []
    entries = [
        (item["name"], round(item["price"] * item["qty"], 2))
        for item in items
    ]
    entries.sort(key=lambda entry: (-entry[1], entry[0]))
    return entries[:n]


def restock_plan(items, target=20):
    plan = {}
    for item in items:
        if item["qty"] < target:
            plan[item["name"]] = target - item["qty"]
    return plan


def category_totals(items):
    totals = {}
    for item in items:
        category = item["category"]
        totals[category] = totals.get(category, 0.0) + item["price"] * item["qty"]
    return {category: round(total, 2) for category, total in totals.items()}
