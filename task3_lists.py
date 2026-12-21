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
    low_items = []
    for item in items: 
        if item["qty"] <= threshold:
            low_items.append((item["qty"], item["name"]))
    low_items.sort()
    names = []
    for entry in low_items:
        names.append(entry[1])
    return names
    pass


def by_category(items):
    # TODO
    groups = {}
    for item in items:
        cat = item["category"]
        if cat not in groups:
            groups[cat] = []
        groups[cat].append(item["name"])
    for cat in groups:
        groups[cat].sort()
    return groups
    pass


def most_valuable(items, n=3):
    # TODO
    valued = []
    for item in items:
        stock_val = round(item["price"] * item["qty"], 2)
        valued.append((-stock_val, item["name"], stock_val))
    valued.sort()
    result = []
    for entry in valued[:n]:
        result.append((entry[1], entry[2]))
    return result
    pass


def restock_plan(items, target=20):
    # TODO
    plan = {}
    for item in items:  
        if item["qty"] < target:
            plan[item["name"]] = target - item["qty"]
    return plan
    pass


def category_totals(items):
    # TODO
    totals = {}
    for item in items:
        cat = item["category"]
        stock_val = item["price"] * item["qty"]
        if cat not in totals:
            totals[cat] = 0.0
        totals[cat] = totals[cat] + stock_val
    result = {}
    for cat in totals:
        result[cat] = round(totals[cat], 2)
    return result
    pass
