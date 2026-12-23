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
    # Create an empty list to store items with low stock
    result = []

    # Loop through each item in the inventory
    for item in items:
        # Check if the item's quantity is less than or equal to the threshold
        if item["qty"] <= threshold:
            # Store the quantity and item name as a tuple
            result.append((item["qty"], item["name"]))

    # Sort the items by quantity, then alphabetically by name
    result.sort()

    # Create an empty list to store only the item names
    names = []

    # Loop through the sorted results
    for item in result:
        # Add the item name to the names list
        names.append(item[1])

    # Return the names of items with low stock
    return names


def by_category(items):
    # Create an empty dictionary to group items by category
    result = {}

    # Loop through each inventory item
    for item in items:
        # Get the item's category and name
        category = item["category"]
        name = item["name"]

        # Check if the category is not yet in the dictionary
        if category not in result:
            # Create an empty list for the new category
            result[category] = []

        # Add the item name to its corresponding category
        result[category].append(name)

    # Loop through each category in the dictionary
    for category in result:
        # Sort the item names alphabetically
        result[category].sort()

    # Return the dictionary containing grouped items
    return result


def most_valuable(items, n=3):
    # Create an empty list to store item names and their stock values
    result = []

    # Loop through each inventory item
    for item in items:
        # Calculate the total value of the item's available stock
        stock_value = round(item["price"] * item["qty"], 2)

        # Store the item name and its stock value as a tuple
        result.append((item["name"], stock_value))

    # Sort items by highest stock value first
    # If values are equal, sort alphabetically by item name
    result.sort(key=lambda x: (-x[1], x[0]))

    # Return only the first n items from the sorted list
    return result[:n]


def restock_plan(items, target=20):
    # Create an empty dictionary to store the restocking requirements
    result = {}

    # Loop through each inventory item
    for item in items:
        # Check if the current quantity is below the target quantity
        if item["qty"] < target:
            # Calculate how many units are needed to reach the target
            result[item["name"]] = target - item["qty"]

    # Return the dictionary containing the restocking plan
    return result


def category_totals(items):
    # Create an empty dictionary to store the total value per category
    result = {}

    # Loop through each inventory item
    for item in items:
        # Get the item's category
        category = item["category"]

        # Calculate the total stock value of the item
        stock_value = item["price"] * item["qty"]

        # Check if the category is not yet in the dictionary
        if category not in result:
            # Initialize the category total to zero
            result[category] = 0

        # Add the item's stock value to its category total
        result[category] += stock_value

    # Loop through each category in the dictionary
    for category in result:
        # Round each category's total value to two decimal places
        result[category] = round(result[category], 2)

    # Return the total inventory value grouped by category
    return result
