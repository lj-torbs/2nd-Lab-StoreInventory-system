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
    low_stock_items = [item["name"] for item in items if item["qty"] <= threshold]
    low_stock_items.sort(key=lambda name: (next(item["qty"] for item in items if item["name"] == name), name))
    return low_stock_items

def by_category(items):
    # TODO
    category_dict = {}
    for item in items:
        category = item["category"]
        name = item["name"]
        if category not in category_dict:
            category_dict[category] = []
        category_dict[category].append(name)    
    return category_dict

def most_valuable(items, n=3):
    # TODO
    stock_values = [(item["name"], round(item["price"] * item["qty"], 2)) for item in items]
    stock_values.sort(key=lambda x: (-x[1], x[0]))      
    return stock_values[:n]


def restock_plan(items, target=20):
    # TODO
    restock_dict = {}
    for item in items:
        if item["qty"] < target:
            restock_dict[item["name"]] = target - item["qty"]
    return restock_dict

def category_totals(items):
    # TODO
    category_totals_dict = {}
    for item in items:      
        category = item["category"]
        stock_value = round(item["price"] * item["qty"], 2)
        if category not in category_totals_dict:
            category_totals_dict[category] = 0
        category_totals_dict[category] += stock_value
    return category_totals_dict 