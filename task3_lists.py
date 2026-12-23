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
            result.append(item)

    result.sort(key=lambda x: (x["qty"], x["name"].lower()))

    return [item["name"] for item in result]


def by_category(items):
    result = {}

    for item in items:
        category = item["category"]

        if category not in result:
            result[category] = []

        result[category].append(item["name"])

    for category in result:
        result[category].sort(key=str.lower)

    return result



def most_valuable(items, n=3):
    result = []

    for item in items:
        stock_value = round(item["price"] * item["qty"], 2)
        result.append((item["name"], stock_value))

    result.sort(key=lambda x: (-x[1], x[0].lower()))

    return result[:n]

def restock_plan(items, target=20):
    result = {}

    for item in items:
        if item["qty"] < target:
            result[item["name"]] = target - item["qty"]

    return result



def category_totals(items):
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



if __name__ == "__main__":
    items = [
        {"sku": "BK-001", "name": "Python Book", "qty": 12, "price": 450.0, "category": "Books"}
    ]

    print(low_stock(items))
    print(by_category(items))
    print(most_valuable(items))
    print(restock_plan(items))
    print(category_totals(items))
