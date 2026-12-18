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
    low = []
    for item in items:
        if item["qty"] <= threshold:
            low.append(item)

    low.sort(key=lambda x: (x["qty"], x["name"]))

    return [item["name"] for item in low]

    # TODO
    pass


def by_category(items):
    # TODO
    result = {}

    for item in items:
        category = item["category"]

        if category not in result:
            result[category] = []

        result[category].append(item["name"])

    for category in result:
        result[category].sort()

    return result

    pass


def most_valuable(items, n=3):
    # TODO
    values = []

    for item in items:
        stock_value = round(item["price"] * item["qty"], 2)
        values.append((item["name"], stock_value))

    values.sort(key=lambda x: (-x[1], x[0]))

    return values[:n]

    pass


def restock_plan(items, target=20):
    # TODO
    result = {}

    for item in items:
        if item["qty"] < target:
            result[item["name"]] = target - item["qty"]

    return result
    pass


def category_totals(items):
    # TODO
    result = {}

    for item in items:
        category = item["category"]
        stock_value = item["price"] * item["qty"]

        if category not in result:
            result[category] = 0

        result[category] += stock_value

    for category in result:
        result[category] = round(result[category], 2)

    return result
    pass
