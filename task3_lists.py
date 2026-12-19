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
    # TODO
    filtered = [item for item in items if item["qty"] <= threshold]
    filtered.sort(key=lambda x: (x["qty"], x["name"]))
    return [item["name"] for item in filtered]
    pass


def by_category(items):
    # TODO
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
    # TODO
    values = [
        (item["name"], round(item["price"] * item["qty"], 2))
        for item in items
    ]
    values.sort(key=lambda x: (-x[1], x[0]))
    return values[:n]
    pass


def restock_plan(items, target=20):
    # TODO
    return {
        item["name"]: target - item["qty"]
        for item in items
        if item["qty"] < target
    }
    pass


def category_totals(items):
    # TODO
    totals = {}
    for item in items:
        cat = item["category"]
        val = item["price"] * item["qty"]
        totals[cat] = totals.get(cat, 0) + val
    return {cat: round(val, 2) for cat, val in totals.items()}
    pass
