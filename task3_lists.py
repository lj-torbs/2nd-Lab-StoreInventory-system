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
    low_stock_items = [item["name"] for item in items if item["qty"] <= threshold]
    low_stock_items.sort(key=lambda name: (next(item["qty"] for item in items if item["name"] == name), name))
    return low_stock_items


def by_category(items):
    category_dict = {}
    for item in items:
        category = item["category"]
        name = item["name"]
        if category not in category_dict:
            category_dict[category] = []
        category_dict[category].append(name)
    
    for names in category_dict.values():
        names.sort()
    
    return category_dict


def most_valuable(items, n=3):
    stock_values = [(item["name"], round(item["price"] * item["qty"], 2)) for item in items]
    stock_values.sort(key=lambda x: (-x[1], x[0]))
    return stock_values[:n]


def restock_plan(items, target=20):
    restock_dict = {}
    for item in items:
        if item["qty"] < target:
            restock_dict[item["name"]] = target - item["qty"]
    return restock_dict


def category_totals(items):
    category_totals_dict = {}
    for item in items:
        category = item["category"]
        stock_value = round(item["price"] * item["qty"], 2)
        if category not in category_totals_dict:
            category_totals_dict[category] = 0
        category_totals_dict[category] += stock_value
    
    for category in category_totals_dict:
        category_totals_dict[category] = round(category_totals_dict[category], 2)
    
    return category_totals_dict


if __name__ == "__main__":
    # Example usage
    items = [
        {"sku": "BK-001", "name": "Python Book", "qty": 12, "price": 450.0, "category": "Books"},
        {"sku": "BK-002", "name": "Java Book", "qty": 3, "price": 400.0, "category": "Books"},
        {"sku": "EL-001", "name": "Wireless Mouse", "qty": 25, "price": 150.0, "category": "Electronics"},
        {"sku": "EL-002", "name": "USB Cable", "qty": 0, "price": 50.0, "category": "Electronics"},
    ]
    print(low_stock(items)) 
    print(by_category(items))  
    print(most_valuable(items))  
    print(restock_plan(items))  
    print(category_totals(items))  