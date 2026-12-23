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
def stock_value(item):
    return round(item["price"] * item["qty"], 2)

def low_stock(items, threshold=5):
    low = [item for item in items if item["qty"] <= threshold]
    low = sorted(low, key=lambda item: (item["qty"], item["name"]))
    return [item["name"] for item in low]

def by_category(items):
    result = {}
    for item in items:
        category = item["category"]
        if category not in result:
            result[category] = []
        result[category].append(item["name"])
    for names in result.values():
        names.sort()
    return result

def most_valuable(items, n=3):
    sorted_items = sorted(items, key=lambda item: (-stock_value(item), item["name"]))
    top_n = sorted_items[:n]
    return [(item["name"], stock_value(item)) for item in top_n]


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
        if category not in totals:
            totals[category] = 0
        totals[category] += stock_value(item)
    return {category: round(value, 2) for category, value in totals.items()}
