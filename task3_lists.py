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
    result = []

    for item in items:
        if item["qty"] <= threshold:
            result.append(item["name"])
            # Adds the name if quantity is at or below the threshold

    result.sort()
    # Sorts names alphabetically

    return sorted(result, key=lambda name: (next(item["qty"] for item in items if item["name"] == name), name))
    pass
    # Returns names by lowest quantity first, then alphabetically


def by_category(items):
    result = {}

    for item in items:
        category = item["category"]

        if category not in result:
            result[category] = []
            # Creates a new category

        result[category].append(item["name"])
        # Adds the item name to its category

    for category in result:
        result[category].sort()
        # Sorts names alphabetically

    return result
    pass
    # Returns the category dictionary


def most_valuable(items, n=3):
    result = []

    for item in items:
        value = item["price"] * item["qty"]
        result.append((item["name"], round(value, 2)))
        # Calculates and stores stock value

    result.sort(key=lambda x: (-x[1], x[0]))
    # Sorts highest value first

    return result[:n]
    pass
    # Returns only the first n items


def restock_plan(items, target=20):
    result = {}

    for item in items:
        if item["qty"] < target:
            result[item["name"]] = target - item["qty"]
            # Calculates how many items are needed

    return result
    pass
    # Returns the restock plan


def category_totals(items):
    result = {}

    for item in items:
        category = item["category"]
        value = item["price"] * item["qty"]

        if category not in result:
            result[category] = 0
            # Creates a category total

        result[category] += value
        # Adds the stock value

    for category in result:
        result[category] = round(result[category], 2)
        # Rounds the total to 2 decimal places

    return result
    pass
    # Returns the category totals


# Practice code
if __name__ == "__main__":
    items = [
        {"sku": "EL-101", "name": "Wireless Mouse", "qty": 5,
         "price": 350.0, "category": "Electronics"},
        {"sku": "BK-002", "name": "Python Book", "qty": 2,
         "price": 450.0, "category": "Books"},
        {"sku": "ST-003", "name": "Notebook", "qty": 0,
         "price": 50.0, "category": "Stationery"},
        {"sku": "EL-104", "name": "Keyboard", "qty": 8,
         "price": 750.0, "category": "Electronics"}
    ]

    print(low_stock(items))
    print(by_category(items))
    print(most_valuable(items))
    print(restock_plan(items))
    print(category_totals(items))