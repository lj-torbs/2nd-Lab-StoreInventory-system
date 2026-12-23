# Task 1: Bug hunt (10 points)
#
# inventory_summary(items) must return three things for a list of items:
#     (total units, total stock value, number of out-of-stock items)
# Each item is a dictionary like {"sku": "BK-001", "name": "Atlas", "qty": 3, "price": 300.0, "category": "Books"}.
#   total units        = the qty of all items added together
#   total stock value  = price x qty for every item, added together, rounded to 2 decimals
#   out-of-stock items = how many items have qty equal to 0
#
# The function below was written by a tired classmate and it gives wrong answers.
# There are THREE mistakes. Run the tests, find them all, and fix them.
# Keep the function name and its parameter. Do not call input() in this file.
#
# Your commit message must say what the bugs were (example: "Fix inventory_summary bugs: ...").
def inventory_summary(items):
    # Initialize variables to store total units, total inventory value, and out-of-stock items
    units = 0
    value = 0
    out = 0

    # Loop through each item in the inventory list
    for item in items:
        # Add the item's quantity to the total number of units
        units = units + item["qty"]

        # Calculate the item's total value and add it to the inventory value
        value = value + (item["price"] * item["qty"])

        # Check if the items quantity is zero
        if item["qty"] == 0:
            out = out + 1

    # Return total units, total inventory value rounded to 2 decimal places,
    # and the number of out-of-stock items
    return units, round(value, 2), out
